import base64, json
def uri(f): return 'data:image/jpeg;base64,'+base64.b64encode(open(f,'rb').read()).decode()
rooms=[
 ('photo/03_living_8s_web.jpg','Living area','Cove-lit false ceiling, wooden fluted panels and an open view to the balcony.'),
 ('photo/04_feature_wall_11s_web.jpg','Statement marble wall','A book-matched marble feature wall framed by LED strips.'),
 ('photo/05_dining_14s_web.jpg','Dining with chandelier','A glass-globe chandelier under a recessed ceiling, on high-gloss marble floors.'),
 ('photo/06_lounge_17s_web.jpg','Panelled lounge','Wall moulding, brass sconces and track spotlights for a hotel-like finish.'),
 ('photo/07_bedroom_18.5s_web.jpg','Bedroom wing','Soft panelled walls and layered lighting. Wardrobes in all rooms.'),
 ('photo/02_balcony_6.5s_web.jpg','Step out to the balcony','Floor-to-ceiling sliding glass doors open onto a green-facing balcony.'),
]
caps=''.join(f'<div class="ov bottom" data-room="{i}"><div class="card"><div class="eyebrow">Room {i+1:02d} / 06</div><h3 class="serif">{t}</h3><p>{d}</p></div></div>\n' for i,(f,t,d) in enumerate(rooms))
s=open('film_template.html',encoding='utf-8').read()
s=s.replace('__CAPTIONS__',caps).replace('__EXT__',uri('photo/facade_web.jpg')).replace('__THUMB__',uri('photo/thumb_web.jpg')).replace('__ROOMS__',json.dumps([{'src':uri(f)} for f,_,_ in rooms]))
open('Kesar_Sector89_Demo.html','w',encoding='utf-8').write(s); print(len(s)//1024,'KB')
