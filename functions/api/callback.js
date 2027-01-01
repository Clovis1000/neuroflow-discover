export async function onRequestGet({request,env}){
  const url=new URL(request.url),state=url.searchParams.get("state");
  if(!state||!(request.headers.get("Cookie")||"").includes("st="+state))return new Response("Estado inválido",{status:403});
  const r=await fetch("https://github.com/login/oauth/access_token",{method:"POST",headers:{Accept:"application/json","Content-Type":"application/json"},body:JSON.stringify({client_id:env.GITHUB_CLIENT_ID,client_secret:env.GITHUB_CLIENT_SECRET,code:url.searchParams.get("code")})});
  const d=await r.json();
  if(!d.access_token)return new Response("Falha no login",{status:401});
  const msg="authorization:github:success:"+JSON.stringify({token:d.access_token,provider:"github"});
  const o=JSON.stringify(url.origin);
  return new Response(`<script>addEventListener("message",e=>{if(e.origin===${o})opener.postMessage(${JSON.stringify(msg)},${o})},{once:true});opener.postMessage("authorizing:github",${o})</script>`,{headers:{"Content-Type":"text/html","Cache-Control":"no-store"}});
}
