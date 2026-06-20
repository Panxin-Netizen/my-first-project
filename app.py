import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="AI理赔材料清单助手", page_icon="📋")
st.title("📋 AI理赔材料清单生成器")
st.write("描述你的事故情况，AI自动生成理赔需要准备的材料清单和流程指引")

# 初始化客户端
client = OpenAI(
    api_key="sk-1bad71f8ab1b4d078ce0427e3fdec134",
    base_url="https://api.deepseek.com"
)

# 事故类型选择
accident_type = st.selectbox(
    "选择事故类型",
    ["车险事故", "意外伤害", "疾病住院", "其他"]
)

description = st.text_area("描述事故经过（越详细越好）", height=150)

if st.button("生成材料清单"):
    if description:
        with st.spinner("AI正在分析..."):
            prompt = f"""
你是一个专业的保险理赔助手。用户发生了以下事故：

事故类型：{accident_type}
事故描述：{description}

请按以下格式输出：
1. 事故类型判断（属于什么险种，为什么）
2. 理赔材料清单（逐项列举，每项说明去哪里获取）
3. 处理流程建议（按时间顺序，第一步做什么、第二步做什么）

用清晰的分点格式，语言简洁易懂。
"""
            try:
                response = client.chat.completions.create(
                    model="deepseek-chat",
                    messages=[{"role": "user", "content": prompt}],
                    stream=False
                )
                result = response.choices[0].message.content
                st.markdown("### 📄 理赔指引")
                st.markdown(result)
            except Exception as e:
                st.error(f"出错了：{e}\\n\\n请检查API Key是否正确填写，或网络是否正常。")
    else:
        st.warning("请先描述事故经过")