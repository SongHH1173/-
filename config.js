/* =========================================================
   라면도감 · Ramen Dex — 환경 설정
   ---------------------------------------------------------
   Supabase 프로젝트의 Settings → API 에서 두 값을 복사해 넣는다.
   두 값이 비어 있으면(=이 파일 그대로) 로컬 미리보기 모드로,
   v8과 똑같이 브라우저 localStorage에만 저장된다.

   SUPABASE_ANON_KEY 는 공개되어도 되는 anon(publishable) 키다.
   service_role 키는 절대 여기에 넣지 않는다.
   ========================================================= */
window.RAMEN_CONFIG = {
  // 예: "https://abcdefghijklmno.supabase.co"
  SUPABASE_URL: "",

  // 예: "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...."
  SUPABASE_ANON_KEY: "",

  // 로그인 리다이렉트 기준 주소. 비워 두면 현재 페이지(location.origin + pathname)를 쓴다.
  // Supabase Auth → URL Configuration 의 Redirect URLs 에도 같은 주소를 등록해야 한다.
  SITE_URL: ""
};
