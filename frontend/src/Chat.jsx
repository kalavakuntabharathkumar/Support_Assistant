import{useState}from'react';
export default function Chat(){
 const[q,setQ]=useState(''),[busy,setBusy]=useState(false),[messages,setMessages]=useState([{role:'assistant',text:'Hi! Ask me about payment failures, refunds, or account safety.'}]);
 async function send(e){e.preventDefault();const value=q.trim();if(!value||busy)return;setMessages(x=>[...x,{role:'user',text:value}]);setQ('');setBusy(true);
 try{const r=await fetch(import.meta.env.VITE_API_URL||'http://localhost:8000/api/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({question:value})});if(!r.ok)throw new Error('Assistant temporarily unavailable.');const d=await r.json();setMessages(x=>[...x,{role:'assistant',text:d.answer,sources:d.sources,escalated:d.escalated}]);}
 catch(err){setMessages(x=>[...x,{role:'assistant',text:err.message}]);}finally{setBusy(false);}}
 return <main className="shell"><header><b className="mark">P</b><div><h1>Payments Help</h1><p>Policy-aware support assistant</p></div><span>● Online</span></header>
 <section className="conversation" aria-live="polite">{messages.map((m,i)=><article key={i} className={'message '+m.role}><div>{m.text}</div>{m.sources?.length>0&&<small>Sources: {m.sources.join(', ')}</small>}{m.escalated&&<small>Please contact a support representative.</small>}</article>)}{busy&&<article className="message assistant">Checking payment policies…</article>}</section>
 <form onSubmit={send}><input value={q} onChange={e=>setQ(e.target.value)} placeholder="Ask about a refund or payment…" maxLength="1000"/><button disabled={busy||!q.trim()}>Send</button></form><footer>Never share your PIN, CVV, password, or OTP in chat.</footer></main>;
}