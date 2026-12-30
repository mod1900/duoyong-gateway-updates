# 多用网关 · 应用内更新

「多用网关」(com.duoyong.gateway) 的静态版本清单与安装包镜像仓库，App 里的「设置 → 应用更新」会读取这里的 `update.json`。

## 文件

- `update.json`：版本清单，App 依次从 raw.githubusercontent、jsDelivr（cdn / fastly / gcore）、GitHub 加速代理拉取
- `apk/DuoyongGateway_<版本>.apk.b64`：安装包的 base64 镜像（App 下载后自动解码并校验 SHA-256）
- `release-notes/<版本>.md`：该版本的更新说明（也是 GitHub Release 的正文）
- `scripts/make_update.py`：生成 update.json 的脚本
- `.github/workflows/publish.yml`：发布流水线
- `trigger/publish.txt`：发布触发文件（4 行：版本名 / versionCode / sha256 / 安装包下载地址）

## update.json 字段

| 字段 | 说明 |
| --- | --- |
| versionCode | 整数版本号，严格递增，App 用它判断是否有新版本 |
| versionName | 展示用版本名，如 1.4.3 |
| apkUrl / apkUrls | 安装包下载地址列表（直链或 `.b64` 镜像，App 会依次尝试） |
| sha256 | 安装包 SHA-256，下载后强制校验 |
| sizeBytes | 安装包字节数 |
| notes | 更新说明 |
| forceUpdate | 是否强制更新（当前不使用） |

## 如何发新版本

1. 在 App 工程里把 `AndroidManifest.xml` 与 `build.sh` 的 versionCode / versionName 各加一位
2. 构建并把新 APK 交付上传，拿到可直接下载的 URL，记录 `sha256sum` 与字节数
3. 在 `release-notes/<新版本>.md` 写好更新说明
4. 修改 `trigger/publish.txt` 四行内容并提交，流水线会：
   - 下载 APK 并用 sha256sum 校验
   - 创建 GitHub Release 并上传 APK
   - 生成 `apk/DuoyongGateway_<版本>.apk.b64` 镜像
   - 用 `scripts/make_update.py` 重写 `update.json` 并提交

也可以在 Actions 页面手动触发 `publish-duoyong`，填 version / versionCode / sha256 / url。
