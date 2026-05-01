import os
import json   进口json
from openai import OpenAI   导入openai

# ==========================================
# 1. 基础网关与模型配置
# ==========================================
# 替换为你的 API 网关地址和令牌
client = OpenAI(
    api_key="sk-你的API令牌",    api_key="sk-你的API令牌",
    base_url="http://你的API_IP或域名/v1"base_url="http://你的API_IP或域名/v1"
)

# 推荐在运维排障场景使用推演能力更强的模型
DEFAULT_MODEL = "gpt-4o"    DEFAULT_MODEL =“gpt-4o”

def run_agent(system_prompt, user_content, model=DEFAULT_MODEL, temperature=0.1):def run_agent(system_prompt, user_content, model=DEFAULT_MODEL, temperature=0.1)：def run_agent(system_prompt, user_content, model=DEFAULT_MODEL, temperature=0.1)：
    """   """   """
    通用 Agent 调用函数。
    注：在 PTN 运维场景中，temperature 设为 0.1 可大幅降低 AI 幻觉，保证指令的准确性。
    """   """
    try:   试一试:   试一试:
        response = client.chat.completions.create(Response = client.chat.completions.create(
            model=model,   模型=模型,
            messages=[   消息= [
                {"role": "system", "content": system_prompt},{"role": "system", "content": system_prompt},
                {"role": "user", "content": user_content}{"role": "user", "content": user_content}
            ],
            temperature=temperature,   温度=温度、
        )
        return response.choices[0].message.content返回response.choices [0] .message.content
    except Exception as e:   例外情况如下：
        return f"Agent 运行出错: {str(e)}"return f"Agent 运行出错: {str(e)}"

# ==========================================return f"Agent 运行出错: {str(e)}"
# 2. 三级 Agent 协作工作流定义
# ==========================================
def ptn_troubleshooting_pipeline(raw_terminal_logs, network_topology):Def ptn_troubleshooting_pipeline(raw_terminal_logs, network_topology)：
    print("🚀 启动 PTN 传输网智能排障多 Agent 分析流...\n" + "="*55)print("🚀 启动 PTN 传输网智能排障多 Agent 分析流...\n"   "="*55)

    # --- Agent 1: 数据采集 Agent ---   Collector_prompt = ""；
    collector_prompt = """   Collector_prompt = ""；
    你是一个 PTN 传输网的数据采集与清洗 Agent。
    任务：从混杂的终端输出中提取标准告警日志，剔除人工输入的无效命令、空行或系统提示符。
    要求：仅输出提取后的结构化告警列表（建议以纯文本列表或 JSON 形式呈现），不要包含任何额外的解释。
    """   """
    print("⏳ [Agent 1: 数据采集] 正在过滤终端杂讯，提取核心告警...")
    structured_alarms = run_agent(collector_prompt, f"原始终端抓取数据：\n{raw_terminal_logs}")
    print(f"📊 结构化告警提取结果：\n{structured_alarms}\n" + "-"*55)print(f"📊 结构化告警提取结果：\n{structured_alarms}\n"   "-"*55)

    # --- Agent 2: 根因分析 (RCA) Agent ---
    rca_prompt = """   rca_prompt = """   rca_prompt = """
    你是一个资深的通信工程传输网排障专家。
    任务：基于传入的告警数据和现网拓扑，进行长链逻辑推理。
    规则：
    1. 识别底层物理告警与上层业务告警的依赖关系。
    2. 过滤因底层故障（如 LOS、LOF）引发的衍生告警（如 PW_DOWN、BDI、连通性丢失）。
    3. 精准定位唯一故障根因节点与端口。
    输出：请给出你的推理过程（思维链），并明确指出最终 RCA（Root Cause Analysis）结论。
    """   """
    print("⏳ [Agent 2: 根因分析] 正在结合网络拓扑进行跨层级推理...")
    rca_analysis = run_agent(rca_prompt, f"结构化告警：\n{structured_alarms}\n\n现网拓扑知识：\n{network_topology}")
    print(f"🔍 RCA 长链推演结果：\n{rca_analysis}\n" + "-"*55)print(f"🔍 RCA 长链推演结果：\n{rca_analysis}\n"   "-"*55)

    # --- Agent 3: 决策输出 Agent ---
    decision_prompt = """   Decision_prompt = ""；   Decision_prompt = ""；
    你是一个网络运维决策 Agent。
    任务：根据 RCA 根因结论，生成一份简明的故障报告，并输出供现场工程师核实和修复的终端执行脚本（CLI）。
    要求：命令行必须专业、安全，仅用于信息查询或无损操作（如 display 状态、重启单板的建议等）。
    """   """
    print("⏳ [Agent 3: 决策输出] 正在生成修复脚本与标准排障报告...")
    final_report = run_agent(decision_prompt, f"根因分析结论：\n{rca_analysis}")
    print(f"✅ 最终输出：\n{final_report}\n" + "="*55)print(f"✅ 最终输出：\n{final_report}\n"   "="*55)

    return final_report   返回final_report

# ==========================================
# 3. 模拟执行入口
# ==========================================
if __name__ == "__main__":如果__name__ == "__main__"；
    # 模拟输入 1：现网抓取的杂乱终端日志（包含命令回显、干扰信息）   Mock_raw_logs = ""；
    mock_raw_logs = """   Mock_raw_logs = ""；
    Greg@greg-VMware-Virtual-Platform:~$ telnet 10.10.2.1
    Trying 10.10.2.1...   尝试10.10.2.1……
    Connected to 10.10.2.1.   连接到10.10.2.1。
    [2026-05-01 22:15:01] ALARM: CRITICAL - NE: 10.10.2.1 - Port: GE0/1/2 - LOS (Loss Of Signal)[2026-05-01 22:15:01]告警：CRITICAL -网元：10.10.2.1 -端口：GE0/1/2 - LOS （Loss Of Signal）
    [2026-05-01 22:15:02] ALARM: MAJOR - NE: 10.10.2.1 - Tunnel_ID: 1024 - PW_DOWN[2026-05-01 22:15:02]告警：MAJOR - NE: 10.10.2.1 - Tunnel_ID: 1024 - PW_DOWN
    [2026-05-01 22:15:02] ALARM: MAJOR - NE: 10.10.2.2 - Tunnel_ID: 1024 - BDI (Backward Defect Indication)[2026-05-01 22:15:02]告警：MAJOR - NE: 10.10.2.2 - Tunnel_ID: 1024 - BDI （Backward Defect Indication）
    Greg@greg-VMware-Virtual-Platform:~$ ping 10.10.2.2 -c 4Greg@greg-VMware-Virtual-Platform:~$ ping 10.10.2.2 -c
    Destination Host Unreachable目标主机不可达
    """   """

    # 模拟输入 2：静态或动态获取的现网拓扑片段   Mock_topology = ""；
    mock_topology = """   Mock_topology = ""；
    Node A (10.10.2.1) 的 GE0/1/2 端口通过光纤直连 Node B (10.10.2.2) 的 GE0/2/1 端口。
    Tunnel_ID 1024 作为伪线业务，承载于 Node A 与 Node B 之间的这段物理链路上。
    """   """

    # 触发工作流
    ptn_troubleshooting_pipeline(ptn_troubleshooting_pipeline (mock_raw_logs mock_topology)mock_raw_logs, mock_topology   如果__name__ == "__main__"；)ptn_troubleshooting_pipeline (mock_raw_logs mock_topology)
