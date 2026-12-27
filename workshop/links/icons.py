# One small picture for the browser tab of each page. 64 x 64, no strokes thinner than 4.
S=lambda bg,body:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="13" fill="{bg}"/>{body}</svg>'
def dots(ps,r,f): return ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}"/>' for x,y in ps)
L=lambda d,c,w=5,x='':f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'
F=lambda d,c:f'<path d="{d}" fill="{c}"/>'
BELL='M0-17a4 4 0 0 1 4 4c7 2 9 8 9 15l3 6q1 3-2 3h-28q-3 0-2-3l3-6c0-7 2-13 9-15a4 4 0 0 1 4-4z'
ICONS={
'':S('#cfdcd6',F('M12 16h15v26H12z','#a3261c')+F('M30 24h11v18H30z','#1f2b2a')+F('M44 12h9v30h-9z','#e0a12f')+F('M6 42h52v8H6z','#8d5f34')),
'the-last-laddoo':S('#22284a','<circle cx="32" cy="29" r="15" fill="#f0a52b"/>'+dots([(26,24),(35,21),(39,31),(29,34)],2.6,'#b8641a')+F('M10 43h44q-4 9-14 9H24q-10 0-14-9z','#e9e4d6')),
'open-me-slowly':S('#1f5a55',F('M12 27h40v25H12z','#7a3018')+F('M12 15h40v12H12z','#a04a26')+'<circle cx="32" cy="33" r="5" fill="#f0d9a8"/>'+F('M29.500 34h5l2 11h-9z','#f0d9a8')),
'one-bell-each':S('#7a1222',f'<g transform="translate(32 32) scale(1.350)">{F(BELL,"#f2c14e")}<circle cy="13.500" r="3.600" fill="#f2c14e"/></g>'),
'dont-lift-a-finger':S('#1a1a4d',L('M12 44C6 22 24 10 32 26s26 8 20-8','#ffd84d',5)+'<circle cx="13" cy="46" r="6" fill="#ff6f91"/>'),
'answer-back':S('#ffcb2e','<circle cx="21" cy="42" r="11" fill="#171717"/><circle cx="43" cy="22" r="11" fill="#fff"/>'),
'the-last-one-up':S('#17263c',F('M8 32L32 10l24 22z','#a8402c')+F('M14 32h36v21H14z','#efe7d2')+F('M34 37h10v10H34z','#f7b733')+F('M20 37h10v10H20z','#22354f')),
'soft-pedal':S('#5b7a86',F('M8 14h48v36H8z','#fbf8f0')+F('M19 14h7v21h-7zM38 14h7v21h-7z','#1c1c1c')+L('M22.500 36v14M41.500 36v14','#9aa9ae',2.5)),
'eight-watches':S('#4b2a63','<circle cx="32" cy="32" r="20" fill="#f7a94b"/>'+F('M32 32V12a20 20 0 0 1 14 34z','#d9577a')+'<circle cx="32" cy="32" r="4" fill="#fff4dc"/>'),
'can-you-describe-it':S('#3f7f78',F('M8 33a24 21 0 0 1 48 0q-6-5-12 0-6-5-12 0-6-5-12 0-6-5-12 0z','#17191c')+L('M32 31v17q0 6 6 6t6-6','#7b4a2c',5)),
'the-ladder':S('#2a2458',L('M22 56V22M42 56V22M22 30h20M22 40h20M22 50h20','#d8b98a',4.5)+F('M32 5l3 7.500 8 .500-6.200 5 2 8-6.800-4.400L25.200 26l2-8L21 13l8-.5z','#ff6a3d')),
'there-was-a-heron':S('#b9d3c8',L('M35 50V38M28 50V37','#5a6a46',3.5)+F('M14 34q12-12 30-4l-4-15q0-6 5-6l11 5-9 2q2 10 1 16-4 9-16 9-9 0-18-7z','#3f5d73')),
'three-warnings':S('#f0e4c8',L('M6 24q7-9 13 0t13 0 13 0 13 0','#1f7a86',6)+L('M6 40q7-9 13 0t13 0 13 0 13 0','#1f7a86',6)),
'one-line-every-morning':S('#14110e',L('M32 32c-8-14-22-8-18 0s18 14 18 0c0-14 14-8 18 0s-10 14-18 0zM32 32c14-8 8-22 0-18s-14 18 0 18c14 0 8 14 0 18s-14-10 0-18z','#f4efe4',3.6)),
'the-wrong-line':S('#efe6d0',L('M12 17h40M12 27h40M12 47h40','#5a5a5a',4)+L('M9 38q12-4 23 0t23-1','#c0291c',5)),
'what-i-did-with-the-time':S('#ddd9ee',F('M10 14h8v36h-8zM24 14h16v36H24zM50 14h4v36h-4z','#1d1a3b')+F('M32 12l-6-8h12z','#e8562a')),
'seven-neighbours':S('#f0935a',''.join(L(f'M{x-6} {y-3}q3-1 6 4 3-5 6-4','#1d1c33',3.6) for x,y in[(32,32),(17,24),(32,14),(47,24),(47,41),(32,50),(17,41)])),
'lamps-on-the-river':S('#0d1a38',F('M32 10q11 12 0 22-11-10 0-22z','#ffc65c')+F('M12 35h40q-4 12-20 12T12 35z','#b4562b')+L('M16 54h32','#ffb04a',3,'opacity=".6"')),
'window-seat':S('#6d7683','<rect x="9" y="13" width="46" height="38" rx="9" fill="#10183a"/><circle cx="41" cy="25" r="6" fill="#fff0c4"/>'+F('M9 42h46v0q0 9-9 9H18q-9 0-9-9z','#2d3a2f')),
'sky-tonight':S('#0f3d38',L('M10 22l12-4 10 6 9 5M41 29l2 13 14-2-2-13z','#7fb2a2',2.5)+dots([(10,22),(22,18),(32,24),(41,29),(43,42),(56,40),(55,27)],3.7,'#fdf3cf')),
'it-isnt-just-you':S('#fff',F('M7 16h50q3 0 3 3v24q0 3-3 3H7q-3 0-3-3V19q0-3 3-3z','#f0562e')+dots([(13,25),(22,25),(31,25),(40,25),(49,25),(13,36),(22,36),(31,36),(40,36)],3.5,'#fff')+dots([(17,48),(47,48)],5,'#1c1c1c')),
'existence-doubtful':S('#dcecf2',F('M10 38q5-12 12-13t9-9q7 2 9 9t14 13z','#7ea36b')+L('M7 46h50M14 54h36','#2f6c8f',4,'stroke-dasharray="7 7"')),
'four-twenties':S('#ffc61a','<text x="32" y="45" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-weight="900" font-size="38" fill="#111">97</text>'),
'birds-of-the-indoors':S('#e2542f',F('M16 26h30v15q0 9-9 9H25q-9 0-9-9z','#eef0ee')+F('M13 19h36v7H13zM28 12h6v7h-6z','#c9ced0')+F('M46 30l12 5-12 5z','#f5b81c')+'<circle cx="38" cy="33" r="3.500" fill="#161616"/>'),
'banyan-halt':S('#8d83ad',F('M8 28q0-16 24-17t24 17q-4 7-12 5-6 4-12 0-6 4-12 0-8 2-12-5z','#2f6b3a')+L('M32 32v22M22 33v13M42 33v13M15 32v9M49 32v9','#6b4a2f',4)+F('M5 52h54v5H5z','#c98f56')),
'one-line-kolam':S('#a32c1b',L('M32 10C52 10 54 32 32 32S12 54 32 54 54 32 32 32 12 10 32 10z','#fff',4.5)+dots([(32,21),(32,43)],3.5,'#ffd166')),
'two-dozen-clues':S('#12393d',F('M9 9h14v14H9zM25 9h14v14H25zM41 9h14v14H41zM9 25h14v14H9zM41 25h14v14H41zM9 41h14v14H9zM25 41h14v14H25zM41 41h14v14H41z','#fff')+F('M9 9h14v14H9z','#ff9a62')),
'once-round':S('#54438a','<circle cx="32" cy="32" r="13" fill="#7463ad"/>'+F('M32 19a13 13 0 0 1 0 26 18 18 0 0 0 0-26z','#fbf3d8')+L('M4 50C10 50 12 48 13 42C8 24 18 11 33 11S56 25 51 42C52 48 54 50 60 50','#fff',4)),
}
