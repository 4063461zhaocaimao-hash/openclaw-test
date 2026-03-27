# Auto Backup Script

自动备份当前目录到 `backup` 文件夹，使用 `shutil` + `datetime`。

## 功能

- ✅ 复制当前目录到带时间戳的备份文件夹
- ✅ 自动清理旧备份（保留最近 7 份）
- ✅ 支持自定义源目录和备份目录
- ✅ 支持定时任务（crontab）

## 使用方法

### 基本用法

```bash
python backup.py
```

### 指定源目录

```bash
python backup.py -s /path/to/backup
```

### 指定备份目录

```bash
python backup.py -d my_backups
```

### 修改保留份数

```bash
python backup.py --keep 10
```

## 定时任务（Crontab）

每天凌晨 2 点自动备份：

```bash
crontab -e
```

添加：

```
0 2 * * * /usr/bin/python3 /path/to/backup.py >> /var/log/backup.log 2>&1
```

## 备份目录结构

```
.
├── backup/
│   ├── backup_20260101_020000/
│   ├── backup_20260102_020000/
│   └── ...
└── backup.py
```
