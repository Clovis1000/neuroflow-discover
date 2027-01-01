export function onRequestGet({request,env}){
  const state=crypto.randomUUID(),o=new URL(request.url).origin;
  const u=new URL("https://github.com/login/oauth/authorize");
  u.search=new URLSearchParams({client_id:env.GITHUB_CLIENT_ID,redirect_uri:o+"/api/callback",scope:"public_repo",state});
  if(env.PRIVATE_REPO==="true")u.searchParams.set("scope","repo");
  return new Response(null,{status:302,headers:{Location:u,"Set-Cookie":`st=${state}; HttpOnly; Secure; SameSite=Lax; Path=/api; Max-Age=600`}});
}
