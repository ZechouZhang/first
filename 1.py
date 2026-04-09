import pandas as pd
import matplotlib.pyplot as plt

# 完整数据集（已核对所有时间档）
data = {
    'Name': ['小麦', '胡萝卜', '番茄', '蘑菇', '土豆', '黄瓜', '向日葵', '玉米', '青椒', '草莓', '大蒜', '香蕉', '蓝莓'],
    'Time_Label': ['30s', '2min', '5min', '20min', '1h', '1h', '1h', '8h', '8h', '16h', '16h', '16h', '32h'],
    'Cost': [0, 1, 2, 11, 35, 41, 36, 266, 274, 457, 453, 1812, 675],
    'Sell': [3, 10, 25, 140, 460, 550, 480, 3420, 3525, 5860, 6030, 19320, 9000],
    'XP': [1, 6, 15, 60, 180, 229, 202, 1526, 1656, 3139, 3398, 1, 7142],
    'Time_Min': [0.5, 2, 5, 20, 60, 60, 60, 480, 480, 960, 960, 960, 1920]
}

df = pd.DataFrame(data)
# 计算每分钟净利润
df['Profit_per_Min'] = (df['Sell'] - df['Cost']) / df['Time_Min']
# 计算每分钟 XP
df['XP_per_Min'] = df['XP'] / df['Time_Min']

# 按照金币效率从高到低排序，作为 X 轴顺序
df_sorted = df.sort_values(by='Profit_per_Min', ascending=False)
# 构造含原始时间的 X 轴标签
x_axis_labels = [f"{n}\n({t})" for n, t in zip(df_sorted['Name'], df_sorted['Time_Label'])]

# ================= 绘图核心部分 =================
# 设置字体为黑体，确保中文显示
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False # 解决负号显示

# 创建画布，适当增加宽度（figsize=(15, 7)）为右侧图例留出空间
fig, ax1 = plt.subplots(figsize=(15, 7))
ax2 = ax1.twinx() # 创建共享 X 轴的第二 Y 轴

# 绘制条形图 (金币效率)
bar = ax1.bar(x_axis_labels, df_sorted['Profit_per_Min'], color='#778899', alpha=0.7, label='单位时间金币净利')
# 绘制折线图 (XP效率)
line, = ax2.plot(x_axis_labels, df_sorted['XP_per_Min'], color='#FF4500', marker='D', markersize=8, linewidth=2, label='单位时间XP')

# --- 解决重叠问题的关键：合并图例并移至右侧外部 ---
lines, labels = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
# loc='upper left' 指图例自身的左上角，bbox_to_anchor=(1.05, 1) 指放置在相对于 ax2 画布的 (1.05, 1) 位置
ax2.legend(lines + lines2, labels + labels2, loc='upper left', bbox_to_anchor=(1.05, 1), borderaxespad=0., fontsize=11, frameon=False)

# 设置轴标签和标题
ax1.set_ylabel('金币效率 (每分钟净利)', color='#4682B4', fontsize=12)
ax2.set_ylabel('经验效率 (每分钟XP)', color='#D2691E', fontsize=12)
ax1.set_xlabel('作物名称 (及其收获周期)', fontsize=12)
# 增加标题高度 padding=30
plt.title('各时间档位作物收益率深度对比分析', pad=30, fontsize=16, fontweight='bold')

# 设置网格
plt.grid(axis='y', linestyle='--', alpha=0.5)

# 使用 layout='tight' 或 plt.tight_layout() 自动调整布局，防止标签被切掉
plt.tight_layout()
# 此时如果右侧图例仍有轻微切掉，可以使用 subplots_adjust 进行微调
# fig.subplots_adjust(right=0.85)

# ================= 显示图表 =================
plt.show()