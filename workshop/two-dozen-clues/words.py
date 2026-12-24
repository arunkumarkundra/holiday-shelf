import json,re
from wordfreq import zipf_frequency as z
W=json.load(open('wl/package/index.json'))
S=set(W); out=[]
for w in W:
    if 3<=len(w)<=9 or len(w)==13:
        f=z(w,'en')
        if f<2.3: continue
        # inflections are dull in a grid
        pen=0
        if w.endswith('s') and not w.endswith('ss') and w[:-1] in S: pen+=.9
        if w.endswith('ed') and (w[:-2] in S or w[:-1] in S): pen+=.8
        if w.endswith('ing') and (w[:-3] in S or w[:-3]+'e' in S): pen+=.35
        if w.endswith('ly') and w[:-2] in S: pen+=.4
        out.append((w.upper(),round(min(f,4.6)-pen,2)))
for w in '''TIRAMISU HAIKU BAYOU CARIBOU PLATEAU SUDOKU KUNGFU THANKYOU BLESSYOU TIMBUKTU HONOLULU VISHNU TELUGU MARABOU TOYOU SEEYOU IMPROMPTU MENU EMU GNU TOFU THOU TUTU UNDUE MILIEU
DELHI GANDHI HINDI KARACHI MARATHI KOCHI PUNJABI MUMBAI NILGIRI BASMATI CHAPATI TANDOORI BENGALI RAVIOLI SALAMI KHAKI LASSI TULSI DHOTI ROTI SARI HIFI WIFI CORGI LATHI MUFTI YETI OKAPI SWAMI YOGI TSUNAMI SAMURAI SAFARI
YONDER YEOMAN YESMAN YODEL YODELLER YACHTING KERALA KOLKATA KOALA KEBAB KIMONO KISMET KRISHNA KNEECAP KEEPSAKE KEEPFIT KEEPCALM KNOWHOW INHALF INBRIEF INITSELF
OUTOFIT OUTFIT ONTIME ONEOFF TAKEFIVE TEATIME TAKEOFF TAKECARE TIPTOE HALFTIME HANDSOFF HOLDOFF ENROUTE AGAMUFFIN NOTHING NIGHTOWL NEWYEAR FARMORE FIVESTAR FORGOOD OPENHEART OLDHAT ONFOOT'''.split(): out.append((w,4.2))
json.dump(sorted(set(out)),open('words.json','w')); print(len(out))
