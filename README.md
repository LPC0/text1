演示说明
=======

简要说明：

- 页面：index.html
- 脚本：main.js（已指向相对路径 `date/MySchool/text1.glb`）

使用方法：

1. 确保模型文件位于：`date/MySchool/text1.glb`（相对于本 `WebApp` 目录）。
2. 在浏览器中直接打开 `index.html`（推荐通过本地服务器，例如使用 Python 简易服务器或 VSCode Live Server）：

```bash
# 在 WebApp 目录下运行（示例使用 Python 3）
python -m http.server 8000
# 然后在浏览器打开 http://localhost:8000
```

备注：
- 该示例使用 Cesium CDN（1.136）。若需离线运行，可将 Cesium 的 `Build/Cesium` 整个目录复制到项目中并修改 `window.CESIUM_BASE_URL`。
- 若模型体积较大或需要更好的浏览性能，建议将 `.glb` 转为 `3D Tiles` 或使用 glTF + Draco/KTX2 压缩并进行切片处理。
