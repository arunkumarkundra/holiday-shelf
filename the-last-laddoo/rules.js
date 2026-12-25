// The rules of the house. A house has f floors (0 is the ground) and c rooms on each; a place is floor*c+column.
// A statement is [kind, ...]. told(s,me,at,c) says whether it is true, if everybody is where at says.
(function(root){
const KIND={
 in:(s,me,at)=>at[me]===s[1], notin:(s,me,at)=>at[me]!==s[1],
 up:(s,me,at,c)=>at[me]>=c, down:(s,me,at,c)=>at[me]<c,
 end:(s,me,at,c)=>at[me]%c===0||at[me]%c===c-1, mid:(s,me,at,c)=>at[me]%c>0&&at[me]%c<c-1,
 pin:(s,me,at)=>at[s[1]]===s[2],
 next:(s,me,at,c)=>{const a=at[me],b=at[s[1]];return(a/c|0)===(b/c|0)&&Math.abs(a-b)===1},
 above:(s,me,at,c)=>at[s[1]]===at[me]+c, below:(s,me,at,c)=>at[s[1]]===at[me]-c,
 floor:(s,me,at,c)=>(at[me]/c|0)===(at[s[1]]/c|0), nofloor:(s,me,at,c)=>(at[me]/c|0)!==(at[s[1]]/c|0),
 left:(s,me,at,c)=>at[s[1]]%c<at[me]%c, right:(s,me,at,c)=>at[s[1]]%c>at[me]%c,
 btw:(s,me,at,c)=>{const a=at[me],p=at[s[1]],q=at[s[2]],r=a/c|0;return(p/c|0)===r&&(q/c|0)===r&&Math.abs(p-a)===1&&Math.abs(q-a)===1}};
const who=s=>s[0]==='btw'?[s[1],s[2]]:['pin','next','above','below','floor','nofloor','left','right'].includes(s[0])?[s[1]]:[];
const needsMe=s=>s[0]!=='pin';
const told=(s,me,at,c)=>KIND[s[0]](s,me,at,c);
// every way of putting n people into R rooms, one to a room, in which exactly k statements are false (stops counting at cap)
function count(L,R,c,k,cap){const n=L.length,at=Array(n).fill(-1),used=Array(R).fill(false),out=[];
 // a statement can be judged once everybody in it has a place
 const last=L.map((s,i)=>Math.max(needsMe(s)?i:0,...who(s),0)),by=Array.from({length:n},()=>[]);last.forEach((d,i)=>by[d].push(i));
 (function go(i,bad){if(bad>k||out.length>=cap)return;if(i===n){if(bad===k)out.push(at.slice());return}for(let r=0;r<R;r++){if(used[r])continue;used[r]=true;at[i]=r;let b=bad;for(const j of by[i])if(!told(L[j],j,at,c))b++;go(i+1,b);used[r]=false}at[i]=-1})(0,0);return out}
const O={told,who,needsMe,count};if(typeof module!=='undefined')module.exports=O;else root.Rules=O})(this);
