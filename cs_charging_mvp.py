import pandas as pd
import random
import matplotlib.pyplot as plt

# 解决 Matplotlib 中文显示问题
plt.rcParams['font.sans-serif'] = ['SimHei'] 
plt.rcParams['axes.unicode_minus'] = False

def simulate_changsha_data():
    """
    模拟采集长沙市核心区（芙蓉、天心、岳麓、开福、雨花）的充电站数据
    """
    print(" [Step 1] 正在模拟从多源 API 采集长沙充电站 POI 数据...")
    districts = ["岳麓区", "芙蓉区", "天心区", "开福区", "雨花区"]
    data = []
    # 模拟生成 50 个随机充电站坐标
    for i in range(50):
        data.append({
            "id": i,
            "name": f"充电站_{i+1}",
            "district": random.choice(districts),
            "lng": random.uniform(112.85, 113.05), # 长沙大致经度范围
            "lat": random.uniform(28.10, 28.25),  # 长沙大致纬度范围
            "capacity": random.randint(10, 50)     # 充电桩数量
        })
    return pd.DataFrame(data)

def analyze_supply_demand(df):
    """
    简易空间供需匹配性评估
    """
    print(" [Step 2] 正在利用 AI 逻辑执行空间密度清洗与评估...")
    # 按行政区统计供应能力
    summary = df.groupby("district")["capacity"].sum().reset_index()
    # 模拟需求权重（根据人口或土地利用性质）
    demand_weights = {"岳麓区": 500, "芙蓉区": 300, "天心区": 400, "开福区": 350, "雨花区": 450}
    summary["demand"] = summary["district"].map(demand_weights)
    summary["gap"] = summary["demand"] - summary["capacity"]
    return summary

def visualize_results(df, summary):
    """
    可视化：展示长沙充电站分布及缺口
    """
    print(" [Step 3] 正在生成可视化分析成果图表...")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

    # 1. 空间分布图
    ax1.scatter(df['lng'], df['lat'], s=df['capacity']*2, alpha=0.6, c='blue', label='充电站')
    ax1.set_title("长沙市城区充电站空间分布模拟 (基于坐标清洗)")
    ax1.set_xlabel("经度")
    ax1.set_ylabel("纬度")
    ax1.grid(True, linestyle='--', alpha=0.5)

    # 2. 供需缺口图
    ax2.bar(summary['district'], summary['gap'], color='orange', label='需求缺口')
    ax2.set_title("各行政区充电设施供需缺口评估")
    ax2.set_ylabel("缺口分值 (数值越大代表越需要增设)")
    
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    # 运行全流程
    raw_data = simulate_changsha_data()
    analysis = analyze_supply_demand(raw_data)
    
    print("\n--- 评估结果摘要 ---")
    print(analysis)
    print("-------------------\n")
    
    visualize_results(raw_data, analysis)