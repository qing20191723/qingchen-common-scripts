# 清尘常用脚本仓库

这个仓库用于存放我日常会反复使用的小工具、自动化脚本和 ComfyUI 自定义节点。

## 仓库内容

| 路径 | 用途 |
| --- | --- |
| `ComfyUI-Qingchen-Original-Name-Saver/` | ComfyUI 自定义节点：批量出图时按原图名保存输出图 |
| `extract_douyin.py` | 从抖音分享页提取无水印视频地址并下载 |
| `download_douyin_v2.py` | 旧版抖音下载脚本，依赖外部接口，当前仅保留备份 |

## ComfyUI：按原图名保存输出图

节点包名称：

```text
ComfyUI-Qingchen-Original-Name-Saver
```

节点显示名：

```text
清尘：按原图名保存图像
```

用途：在 Easy-Use `For循环` 或其他批量加载原图的工作流中，把第 `0/1/2...` 张输出图保存为对应原图的文件名，例如：

```text
1.jpg  -> 1.png
2.jpg  -> 2.png
10.jpg -> 10.png
```

详细接线方法见：

```text
ComfyUI-Qingchen-Original-Name-Saver/README.md
```

### 下载与安装

#### 方法一：下载 ZIP

1. 打开仓库页面：`https://github.com/qing20191723/qingchen-common-scripts`
2. 点击 `Code`。
3. 点击 `Download ZIP`。
4. 解压后，把 `ComfyUI-Qingchen-Original-Name-Saver` 文件夹复制到：

```text
ComfyUI/custom_nodes/
```

最终路径应类似：

```text
ComfyUI/custom_nodes/ComfyUI-Qingchen-Original-Name-Saver/__init__.py
```

#### 方法二：使用 Git 下载

```powershell
git clone https://github.com/qing20191723/qingchen-common-scripts.git
```

然后把仓库里的 `ComfyUI-Qingchen-Original-Name-Saver` 文件夹复制到：

```text
ComfyUI/custom_nodes/
```

复制完成后重启 ComfyUI。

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

## 测试

运行 ComfyUI 节点测试：

```powershell
python -m unittest discover -s .\ComfyUI-Qingchen-Original-Name-Saver\tests
```
