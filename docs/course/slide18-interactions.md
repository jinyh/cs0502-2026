# 计算机视觉｜两个课堂案例

配合 2026 年 12 月 14 日 Slide18 使用。上半场用固定滤波核追踪一个像素，下半场追踪卷积神经网络（CNN）的一个输出格，再看整张图怎样得到类别分数。每次先让学生预测，再操作和说明依据。

| 课堂案例 | 建议讲法 | 学生要解释的问题 |
|---|---|---|
| [图像滤波与 Sobel](../../code/visualizations/image-filtering.html) | 约 6 分钟，配合箱式平滑、边缘检测和手算 | 为什么同一片像素可以得到一个平滑值和两个带符号的边缘响应？ |
| [CNN 滑窗与图像分类](../../code/visualizations/cnn-convolution.html) | 单层卷积配合手算约 10 分钟，条纹分类随新增讲解约 3 分钟 | 为什么改变步幅和填充会改变输出尺寸？卷积、ReLU、最大池化和全连接分别做了什么？ |

演示可直接在浏览器中离线打开。在 PAI-DSW Quickstart 中加载课程 helper 后，也可以任选一行运行。课程助教可用 `/demo L19` 查找。

```python
show_visualization("image-filtering.html", height=850)
show_visualization("cnn-convolution.html", height=950)
```

## 1. 同一块像素怎样给出平滑值和边缘

1. 保持「课堂算例」和中间窗口。让学生从左到右逐行相加，再点「下一项乘加」核对。箱式平均为 270 ÷ 9 = 30。
2. 保持窗口不动，切换 Sobel X 和 Sobel Y，先预测符号再核对。两个响应分别是 −150 和 −50。讲清 Sobel X 比较左右，对竖直边缘更敏感。勾选「显示绝对值」后，响应图显示 150 和 50 的幅值。
3. 换成竖直边缘或水平边缘，比较两方向的响应。再试「竖直边缘 + 亮噪点」，解释为什么噪点本身也会使附近的 Sobel 响应增大。让学生指出箱式平均对噪点和边缘各有什么影响。

塞维利亚大学的教学页用浏览器即时展示箱式平滑和 Sobel 的效果。MIT CSAIL 讲义把两个方向的局部梯度与垂直、水平边缘联系起来。课堂页把整图效果、输出格和九项乘积连在一起，并按 Slide18 的符号约定使用不翻转的核。 [塞维利亚大学局部图像变换](https://personal.us.es/amirabella/teaching/local_image_transformations.html) · [MIT CSAIL 邻域运算与 Sobel](https://people.csail.mit.edu/fredo/comp-photo-book/03-basic-image-processing-and-isp-06-neighborhood-operations-and-convolution.html)

## 2. 一个核怎样扫出一张特征图

1. 配置 A 的输入为 7×7×3。点一个输出格，依次切换 R、G、B，核对同一窗口的三组逐格乘积相加后只加一次偏置。点「下一个窗口」，观察输入和权重各有什么变化。
2. 先写下 A 和 B 的预测，再切换配置。A 的输出是 5×5×6，B 是 4×4×6，两组都是 168 个参数。把核数改成 4，观察空间尺寸、通道数和参数量各怎样变化。
3. 回到 A，只把步幅改为 3。每轴可放入两个完整窗口，从第 1、4 格起步。请学生指出为什么第 7 格开始的位置被舍弃，再用这个例子解释尺寸公式的向下取整。

Stanford CS231n 的卷积层材料用感受野（receptive field）、步幅（stride）、填充（padding）和共享权重解释输出。Georgia Tech 与 Oregon State 的 CNN Explainer 可以点击一个输出查看具体计算。课堂页把两种操作合在一层可重算的卷积中，并加入讲稿中的 A／B 对照与放不下的候选窗口。页面使用自编的 RGB 数字格和固定教学权重。 [Stanford CS231n 卷积层](https://cs231n.github.io/convolutional-networks/#conv) · [CNN Explainer](https://poloclub.github.io/cnn-explainer/) · [CNN Explainer 论文](https://arxiv.org/abs/2004.15004)

## 3. 一张图怎样得到类别分数

1. 切到「从图片到类别」，选竖条纹。先预测哪个核有响应，再点「卷积」和左上输出格。X 核响应为 −4，另一侧为 4。两个核各给一张图，输出为 4×4×2。
2. 点「ReLU」，核对负值变为 0，形状仍为 4×4×2。点「最大池化」和右上输出格，看到同一通道的四个 4 取最大仍为 4，形状缩为 2×2×2。
3. 点「全连接分类」，看对应通道的四个值怎样相加，得到竖 8、横 0。切换横条纹前先预测。打开训练说明，区分本例用固定权重计算分数的前向过程，与实际训练中由标签和分数算损失、反向传播求梯度、优化器更新参数的过程。
