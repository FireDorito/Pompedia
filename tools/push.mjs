// Stuurt de ochtendmelding. Leest koppelcodes uit env POMPEDIA_PUSH (één code, of meerdere gescheiden door spaties/regels).
// Houdt in .sent/ bij wie vandaag al een melding kreeg (bewaard via actions/cache).
import webpush from 'web-push';
import fs from 'node:fs';
const raw=(process.env.POMPEDIA_PUSH||'').trim();
if(!raw){console.log('Geen koppelcode ingesteld.');process.exit(0)}
const force=process.env.FORCE==='1';
const now=new Date();
const p=Object.fromEntries(new Intl.DateTimeFormat('en-CA',{timeZone:'Europe/Amsterdam',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',hourCycle:'h23'}).formatToParts(now).map(x=>[x.type,x.value]));
const day=`${p.year}-${p.month}-${p.day}`,hm=`${p.hour}:${p.minute}`;
fs.mkdirSync('.sent',{recursive:true});
const L=['Goedemorgen! Je boek van vandaag staat klaar. Een kwartier, en je bent weer iets wijzer.','Nieuwe dag, nieuw boek. Je reeks wacht op je.','Koffie erbij? Je boek van vandaag ligt klaar in Pompedia.','Eén boek per dag, dat telt op. Vandaag staat er weer een klaar.','Goedemorgen! Even 15 minuten voor jezelf: je boek van vandaag wacht.'];
const body=L[Math.floor(now.getTime()/864e5)%L.length];
let n=0;
for(const code of raw.split(/\s+/).filter(Boolean)){
  let c;try{c=JSON.parse(Buffer.from(code,'base64').toString())}catch(e){console.log('Ongeldige koppelcode overgeslagen.');continue}
  const id=c.k.slice(-12).replace(/[^A-Za-z0-9]/g,'x');
  const mark=`.sent/${id}-${day}`;
  if(!force&&(fs.existsSync(mark)||hm<c.t||hm>='12:00'))continue;
  try{
    await webpush.sendNotification(c.s,JSON.stringify({title:'Pompedia',body}),{vapidDetails:{subject:'https://firedorito.github.io/Pompedia/',publicKey:c.k,privateKey:c.p},TTL:4*3600,urgency:'normal'});
    if(!force)fs.writeFileSync(mark,'1');n++;console.log('Melding verstuurd.');
  }catch(e){console.log('Versturen mislukt:',e.statusCode||'',(e.body||e.message||'').toString().slice(0,200))}
}
for(const f of fs.readdirSync('.sent'))if(!f.endsWith(day))fs.unlinkSync('.sent/'+f);
fs.writeFileSync(process.env.GITHUB_OUTPUT||'/dev/null',`sent=${n}\n`,{flag:'a'});
