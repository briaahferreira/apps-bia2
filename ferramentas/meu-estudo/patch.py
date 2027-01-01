import sys
p=sys.argv[1];s=open(p,encoding='utf-8').read()
def R(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(a[:80],s.count(a));s=s.replace(a,b)
# 1. revisões adaptativas
R("const RI=r=>r.e?[1,3,7,15,30]:[1,3,7],revNx=r=>{const I=RI(r),n=arr(r.ok).filter(Boolean).length;return n>=I.length?null:[n,addD(r.d0,I[n])]}",
"const CIC=r=>(r.inc==='a'||(!r.inc&&mat(r.mat)?.peso==='Pesada'))?[1,7,14,28]:[1,7,21,45],RI=r=>r.v?CIC(r):r.e?[1,3,7,15,30]:[1,3,7],revNx=r=>{if(r.v){const n=+r.n||0;return n>=CIC(r).length||!okD(r.nx)?null:[n,r.nx]}const I=RI(r),n=arr(r.ok).filter(Boolean).length;return n>=I.length?null:[n,addD(r.d0,I[n])]}")
R("const novaR=(m,t,d,e,por)=>put('rev',Object.assign({id:nid(),mat:m,t,d0:d||hoje(),ok:[]},e?{e:1,por:por||''}:{}));",
"const novaR=(m,t,d,e,por,x)=>put('rev',Object.assign({id:nid(),mat:m,t,d0:d||hoje(),ok:[]},e?{e:1,por:por||''}:{v:2,n:0,nx:addD(d||hoje(),1)},x||{}));")
# revL novo
i=s.index("const revL=([r,n])=>");j=s.index("\n",i)
s=s[:i]+"""const revL=([r,n])=>{const at=dd(n[1])<0,q=r.v&&!r.e;return `<div class="rvl"><div><b>${esc(r.t)}</b>${at?' <span class="tag atr">atrasada</span>':''}<span class="s">${esc([nmT(r.mat),r.e?'erro':'',(r.e?'acerto ':'revisão ')+(n[0]+1)+' de '+RI(r).length,quando(n[1])].filter(Boolean).join(' · '))}</span>${r.por?`<span class="s">${esc(r.por)}</span>`:''}${q&&dd(n[1])<=0?'<span class="s">Como foi? Se fez questões, pense no % de acerto.</span>':''}</div><div class="row">${q?(dd(n[1])<=0?`<button class="b" data-act="rvq" data-n="2" data-id="${esc(r.id)}">Fui bem <small>(85%+)</small></button><button class="b o" data-act="rvq" data-n="1" data-id="${esc(r.id)}">Mais ou menos</button><button class="b o" data-act="rvq" data-n="0" data-id="${esc(r.id)}">Fui mal <small>(menos de 60%)</small></button>`:''):`<button class="b" data-act="rvok" data-id="${esc(r.id)}">${r.e?'Acertei':'Revisei'}</button>${r.e?`<button class="b o" data-act="rvno" data-id="${esc(r.id)}">Errei</button>`:''}`}<label class="rvd" for="rd-${esc(r.id)}">Mudar dia<input type="date" id="rd-${esc(r.id)}" data-chg="rvdt" data-id="${esc(r.id)}" value="${esc(n[1])}"></label><button class="lnk x" data-act="rvdel" data-id="${esc(r.id)}" aria-label="Apagar">×</button></div></div>`};"""+s[j:]
R("Me lembrar de revisar em 1, 3 e 7 dias","Me lembrar de revisar (amanhã e depois cada vez mais espaçado)",cnt=s.count("Me lembrar de revisar em 1, 3 e 7 dias"))
R("<p>Ele volta em 1, 3 e 7 dias.</p>","<p>Volta amanhã e depois cada vez mais espaçado: 7, 14 e 28 dias nas matérias pesadas, 7, 21 e 45 nas outras. Se você for bem, o intervalo cresce. Se for mal, volta logo. Nunca passa do dia da prova.</p>")
# rever: lista/calendário e caderno de erros movido
R("""rever(){const A=vals('rev').map(r=>[r,revNx(r)]),""","""rever(){if(UI.rvv==='cal')return rvCal();const A=vals('rev').map(r=>[r,revNx(r)]),""")
R("""return `<section class="gr2"><div><h2>Revisar hoje</h2>""","""return `<section style="padding-bottom:0"><div class="row">${RVV()}</div></section><section class="gr2"><div><h2>Revisar hoje</h2>""")
i=s.index('<div class="post r" style="margin-top:16px"><h3>Caderno de erros</h3>');j=s.index('</form></div>',i)+len('</form></div>')
s=s[:i]+"""<div class="post r" style="margin-top:16px"><h3>Caderno de erros</h3><p>${pl(vals('rev').filter(r=>r.e).length,'erro guardado','erros guardados')}. Lá você anota onde errou, o motivo e o que aprendeu, e filtra por matéria.</p><button class="b" data-act="es" data-id="erros">Abrir o caderno de erros</button></div>"""+s[j:]
# ESN
R("const ESN=[['agora','Cronômetro'],['relat','Relatório'],['rever','Revisões'],","const ESN=[['agora','Cronômetro'],['caixas','Minha semana'],['relat','Relatório'],['rever','Revisões'],['erros','Caderno de erros'],")
# SUB.fer com campos novos
i=s.index("fer(){const t=gv('er-t');");j=s.index("toast('Erro guardado')}}",i)+len("toast('Erro guardado')}}")
s=s[:i]+"fer(){const t=gv('er-t');if(!t)return toast('Escreva o que errou');if(novaR(gv('er-m'),t,'',1,gv('er-p'),{pv:gv('er-v'),as:gv('er-a'),mo:gv('er-o'),ap:gv('er-l')})){clr('er-t','er-p','er-v','er-a','er-o','er-l');render();toast('Erro guardado. Volta amanhã para você testar')}}"+s[j:]
# novo código
extra=open(sys.argv[2],encoding='utf-8').read()
R("\nif(window.claude?.hot?.ready)window.claude.hot.ready(start);","\n"+extra+"\nif(window.claude?.hot?.ready)window.claude.hot.ready(start);")
css=open(sys.argv[3],encoding='utf-8').read()
R("</style></head>",css+"\n</style></head>")
open(p,'w',encoding='utf-8').write(s)
print('ok',len(s))
