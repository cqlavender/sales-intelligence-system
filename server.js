const http=require('node:http');
const chat=require('./api/chat.js');
http.createServer(async(req,res)=>{
 res.status=function(n){this.statusCode=n;return this;};
 res.json=function(data){this.setHeader('Content-Type','application/json; charset=utf-8');this.end(JSON.stringify(data));return this;};
 if(req.url==='/healthz'&&req.method==='GET')return res.status(200).json({ok:true});
 if(req.url!=='/api/chat')return res.status(404).json({error:'Not found'});
 try{
  if(req.method==='POST'){
   let chunks=[],size=0;
   for await(const chunk of req){size+=chunk.length;if(size>65536){res.status(413).json({error:'Request too large'});return;}chunks.push(chunk);}
   req.body=Buffer.concat(chunks).toString('utf8');
  }
  await chat(req,res);
 }catch{if(!res.headersSent)res.status(500).json({error:'Request failed'});else res.end();}
}).listen(Number(process.env.PORT||8080),'0.0.0.0');
