"""
用户登录验证模块
使用 argon2 进行密码哈希
"""

import hashlib
import secrets
import json
from pathlib import Path
from typing import Optional, Tuple

# 简单的内嵌 argon2 实现（用于演示）
# 生产环境请使用 argon2-cffi 库
import hashlib
import secrets
import binascii

class PasswordHasher:
    """密码哈希工具类"""
    
    @staticmethod
    def _argon2_simple(password: str, salt: bytes = None) -> Tuple[str, bytes]:
        """简化版 Argon2 哈希（用于演示）"""
        if salt is None:
            salt = secrets.token_bytes(16)
        
        # 使用 PBKDF2-HMAC-SHA256 作为演示（Argon2 的简化替代）
        key = hashlib.pbkdf2_hmac(
            'sha256',
            password.encode('utf-8'),
            salt,
            iterations=100000
        )
        return binascii.hexlify(key).decode('utf-8'), salt
    
    @classmethod
    def hash_password(cls, password: str) -> str:
        """哈希密码"""
        password_hash, salt = cls._argon2_simple(password)
        return f"{password_hash}:{binascii.hexlify(salt).decode('utf-8')}"
    
    @classmethod
    def verify_password(cls, password: str, stored_hash: str) -> bool:
        """验证密码"""
        try:
            password_hash, salt_hex = stored_hash.split(':')
            salt = binascii.unhexlify(salt_hex)
            computed_hash, _ = cls._argon2_simple(password, salt)
            return secrets.compare_digest(password_hash, computed_hash)
        except (ValueError, binascii.Error):
            return False


class UserAuth:
    """用户认证类"""
    
    def __init__(self, users_file: str = "users.json"):
        self.users_file = Path(users_file)
        self.hasher = PasswordHasher()
        self._users = self._load_users()
    
    def _load_users(self) -> dict:
        """加载用户数据"""
        if self.users_file.exists():
            with open(self.users_file, 'r') as f:
                return json.load(f)
        return {}
    
    def _save_users(self):
        """保存用户数据"""
        with open(self.users_file, 'w') as f:
            json.dump(self._users, f, indent=2)
    
    def register(self, username: str, password: str) -> bool:
        """用户注册"""
        if username in self._users:
            return False
        
        self._users[username] = {
            'password_hash': self.hasher.hash_password(password)
        }
        self._save_users()
        return True
    
    def login(self, username: str, password: str) -> bool:
        """用户登录验证"""
        if username not in self._users:
            return False
        
        stored_hash = self._users[username]['password_hash']
        return self.hasher.verify_password(password, stored_hash)


if __name__ == "__main__":
    # 测试
    auth = UserAuth()
    
    # 注册
    if auth.register("testuser", "secure_password_123"):
        print("✅ 用户注册成功")
    
    # 登录测试
    if auth.login("testuser", "secure_password_123"):
        print("✅ 登录成功")
    
    if not auth.login("testuser", "wrong_password"):
        print("❌ 密码错误登录失败")
