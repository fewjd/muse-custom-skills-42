# Ref-to-PPTX 本地安装说明（2026-12-16）

- 来源：forguse/ref-to-pptx-skill，提交 490a155，MIT，免费。用户在安全检查警告后再次明确确认安装。
- 位置：~/workspace/custom-skills/ref-to-pptx/（不含 .git）
- Python：专用 .venv（3.12.3），含 python-pptx、XlsxWriter、skia-pathops、uharfbuzz、PyMuPDF、Pillow。
- 导出：vendor/ppt-master 为官方 PPT Master 6.9.0，署名校验通过。
- 浏览器：Playwright 已装到 node_modules；Chromium 内核下载多次超时/断连，改为复用本机已有 Google Chrome 159.0.8154.58（~/workspace/.rec-mv/chrome-extract/opt/google/chrome），通过 .playwright-browsers/ 下的链接接入，未重复下载 184MB 内核。
- 运行任何脚本前先设：export PLAYWRIGHT_BROWSERS_PATH="$HOME/workspace/custom-skills/ref-to-pptx/.playwright-browsers"
- 自检：cd ~/workspace/custom-skills/ref-to-pptx && PLAYWRIGHT_BROWSERS_PATH="$PWD/.playwright-browsers" python3 scripts/setup.py --check
- 后续 Python 命令用 ./.venv/bin/python。
- 字体样本册只含预览索引不含完整字体；选中字体逐款核对作者许可，商用/嵌入/转发分别核对，有疑问不用。
- free-only：不注册付费服务、不填密钥。
