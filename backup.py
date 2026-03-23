#!/usr/bin/env python3
"""
Auto Backup Script
每天自动备份当前目录到 backup 文件夹
使用 shutil + datetime
"""

import shutil
import os
import sys
from datetime import datetime

def backup_directory(source_dir=None, backup_dir="backup"):
    """
    备份当前目录到 backup 文件夹
    
    Args:
        source_dir: 源目录，默认为脚本所在目录
        backup_dir: 备份目录名，默认为 "backup"
    """
    if source_dir is None:
        source_dir = os.path.dirname(os.path.abspath(__file__))
    
    # 创建备份目录
    backup_path = os.path.join(source_dir, backup_dir)
    os.makedirs(backup_path, exist_ok=True)
    
    # 生成带时间戳的备份文件夹名
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_name = f"backup_{timestamp}"
    backup_full_path = os.path.join(backup_path, backup_name)
    
    try:
        # 复制目录
        shutil.copytree(source_dir, backup_full_path)
        
        # 删除备份目录自身，避免递归备份
        shutil.rmtree(backup_full_path)
        
        print(f"✅ 备份成功: {backup_name}")
        print(f"📁 备份位置: {backup_path}/{backup_name}")
        
        # 清理旧备份（保留最近 7 份）
        cleanup_old_backups(backup_path, keep=7)
        
        return True
        
    except Exception as e:
        print(f"❌ 备份失败: {e}")
        return False

def cleanup_old_backups(backup_dir, keep=7):
    """清理旧备份，只保留最近 keep 份"""
    if not os.path.exists(backup_dir):
        return
    
    # 获取所有备份文件夹
    backups = [d for d in os.listdir(backup_dir) if d.startswith("backup_")]
    backups.sort(reverse=True)  # 最新的在前
    
    # 删除多余的旧备份
    if len(backups) > keep:
        for old_backup in backups[keep:]:
            old_path = os.path.join(backup_dir, old_backup)
            shutil.rmtree(old_path)
            print(f"🗑️ 清理旧备份: {old_backup}")

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="自动备份当前目录")
    parser.add_argument("-s", "--source", default=None, help="源目录路径")
    parser.add_argument("-d", "--backup-dir", default="backup", help="备份目录名")
    parser.add_argument("--keep", type=int, default=7, help="保留最近几份备份")
    
    args = parser.parse_args()
    
    print(f"📦 开始备份: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"📂 源目录: {args.source or '当前目录'}")
    
    success = backup_directory(args.source, args.backup_dir)
    
    if success:
        print(f"✅ 备份完成!")
    else:
        print(f"❌ 备份失败!")
        sys.exit(1)
