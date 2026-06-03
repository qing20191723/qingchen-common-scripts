# 清尘常用脚本仓库

这个仓库用于存放我日常会反复使用的小工具和自动化脚本。

## 仓库内容

| 路径 | 用途 |
| --- | --- |
| `extract_douyin.py` | 从抖音分享页提取无水印视频地址并下载 |
| `download_douyin_v2.py` | 旧版抖音下载脚本，依赖外部接口，当前仅保留备份 |

## ComfyUI 节点已拆分

ComfyUI 自定义节点已经单独放到独立仓库，避免下载常用脚本时把节点一起下载，也避免下载节点时带上抖音脚本。

独立节点仓库：

```text
https://github.com/qing20191723/ComfyUI-Qingchen-Original-Name-Saver
```

安装方式：

1. 打开节点仓库页面。
2. 点击 `Code`。
3. 可以直接 `Download ZIP`，也可以用 Git 克隆：

```powershell
cd ComfyUI\custom_nodes
git clone https://github.com/qing20191723/ComfyUI-Qingchen-Original-Name-Saver.git
```

复制或克隆完成后，最终路径应类似：

```text
ComfyUI/custom_nodes/ComfyUI-Qingchen-Original-Name-Saver/__init__.py
```

然后重启 ComfyUI。

## 抖音下载脚本

安装依赖：

```powershell
pip install requests
```

下载视频：

```powershell
python extract_douyin.py https://v.douyin.com/示例链接/
```

指定保存目录：

```powershell
python extract_douyin.py https://v.douyin.com/示例链接/ -o D:\下载
```
