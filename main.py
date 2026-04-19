import requests

class ValorantChecker:
    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.session = requests.Session()
        self.access_token = None
        self.entitlements_token = None
        self.user_id = None
        self.region = None

    def login(self):
        # 실제 구현 시에는 라이엇의 복잡한 Auth 흐름(auth.riotgames.com)을 따라야 합니다.
        # 여기서는 개념적인 흐름만 설명합니다.
        print(f"로그인 시도 중: {self.username}")
        # 인증 성공 시 token들을 저장하는 로직 필요
        self.region = "kr" # 예시로 한국 서버 설정
        return True

    def get_skins(self):
        if not self.region: return
        
        # 소유한 스킨(Skins) 확인 엔드포인트
        url = f"https://pd.{self.region}.a.pvp.net/store/v1/entitlements/{self.user_id}/item-type/e6c301a9-7ad1-4e13-bc40-78a9c2c4afc4"
        headers = {
            "Authorization": f"Bearer {self.access_token}",
            "X-Riot-Entitlements-JWT": self.entitlements_token
        }
        
        response = self.session.get(url, headers=headers)
        if response.status_code == 200:
            skins = response.json().get("Entitlements", [])
            return len(skins)
        return 0

# 실행 예시
if __name__ == "__main__":
    user_id = input("아이디: ")
    user_pw = input("비밀번호: ")
    
    checker = ValorantChecker(user_id, user_pw)
    if checker.login():
        skin_count = checker.get_skins()
        print(f"--- 결과 ---")
        print(f"서버: {checker.region.upper()}")
        print(f"보유 스킨 개수: {skin_count}개")
