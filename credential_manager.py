import json
import os
from pathlib import Path
from cryptography.fernet import Fernet
import base64

class CredentialManager:
    def __init__(self):
        self.config_dir = Path.home() / '.mail_sender_app'
        self.config_dir.mkdir(exist_ok=True)
        self.credentials_file = self.config_dir / 'credentials.enc'
        self.key_file = self.config_dir / 'key.key'

    def _get_or_create_key(self):
        """암호화 키 생성 또는 로드"""
        if self.key_file.exists():
            with open(self.key_file, 'rb') as f:
                return f.read()
        else:
            # Fernet 키 생성 (더 간단한 방법)
            key = Fernet.generate_key()

            with open(self.key_file, 'wb') as f:
                f.write(key)

            # 파일 권한 설정 (Windows에서는 자동으로 사용자만 접근)
            if os.name != 'nt':
                os.chmod(self.key_file, 0o600)

            return key

    def save_credentials(self, smtp_config):
        """SMTP 설정 암호화 저장"""
        try:
            key = self._get_or_create_key()
            fernet = Fernet(key)

            # 설정을 JSON으로 직렬화
            config_json = json.dumps(smtp_config)
            encrypted_data = fernet.encrypt(config_json.encode())

            with open(self.credentials_file, 'wb') as f:
                f.write(encrypted_data)

            if os.name != 'nt':
                os.chmod(self.credentials_file, 0o600)

            return True
        except Exception as e:
            print(f"자격 증명 저장 실패: {e}")
            return False

    def load_credentials(self):
        """저장된 SMTP 설정 복호화 로드"""
        try:
            if not self.credentials_file.exists():
                return None

            key = self._get_or_create_key()
            fernet = Fernet(key)

            with open(self.credentials_file, 'rb') as f:
                encrypted_data = f.read()

            decrypted_data = fernet.decrypt(encrypted_data)
            return json.loads(decrypted_data.decode())

        except Exception as e:
            print(f"자격 증명 로드 실패: {e}")
            return None

    def delete_credentials(self):
        """저장된 자격 증명 삭제"""
        try:
            if self.credentials_file.exists():
                os.remove(self.credentials_file)
            if self.key_file.exists():
                os.remove(self.key_file)
            return True
        except Exception as e:
            print(f"자격 증명 삭제 실패: {e}")
            return False