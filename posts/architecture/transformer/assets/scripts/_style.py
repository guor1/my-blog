"""共享绘图样式 —— 所有配图脚本统一 import 这个模块。

目标渲染环境：mdnice / 微信公众号，因此统一输出 PNG（位图，公众号兼容）。
中文用 SimHei，避免缺字方块。
"""
import matplotlib
matplotlib.use("Agg")  # 无界面后端，纯文件输出
import matplotlib.pyplot as plt
from matplotlib import font_manager

# 注册并设为默认中文字体
_FONT_PATH = r"C:\Windows\Fonts\simhei.ttf"
font_manager.fontManager.addfont(_FONT_PATH)
plt.rcParams["font.sans-serif"] = ["SimHei"]
plt.rcParams["axes.unicode_minus"] = False  # 负号正常显示

# 配色（与正文语义一致：绿=信息满，红=信息弱）
GREEN = "#2e7d32"
GREEN_L = "#66bb6a"
GREY = "#bdbdbd"
RED_L = "#ef9a9a"
RED = "#c62828"
INK = "#222222"


def save(fig, path, dpi=200):
    """统一保存：白底、紧边距、适中 dpi（公众号清晰且不过大）。"""
    fig.savefig(path, dpi=dpi, bbox_inches="tight",
                facecolor="white", edgecolor="none")
    plt.close(fig)
    print(f"saved {path}")
