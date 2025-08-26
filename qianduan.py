import streamlit as st
from langchain.memory import ConversationBufferMemory
from modules.houduan import get_response

# 1.展示标题
st.title("能工智人")

# 2.判断又没有聊天缓存
if "memory" not in st.session_state:# st.session_state 是个字典.
    st.session_state['memory'] = ConversationBufferMemory() # 创建一个缓存对象
    st.session_state['messages'] = [
        {'role': 'assistant', 'content': '你好，我是能工智人，有什么可以帮助你的么？'}
    ]
    st.session_state['conversation_started'] = False

# 3.展示缓存中的消息.
for message in st.session_state['messages']:
    with st.chat_message(message['role']):
        st.write(message['content'])

# 4.展示聊天输入框chat_input
prompt = st.chat_input('请输入您要咨询的问题:')
if prompt:
    # 5.把用户消息加入到缓存中
    st.session_state['messages'].append({'role': 'user', 'content': prompt })
    with st.chat_message('user'):
        st.write(prompt)

    # 加入动画
    with st.spinner("正在思考中..."):
        if not st.session_state['conversation_started']:
            # 第一次真实对话，不使用任何历史
            response = get_response([{'role': 'user', 'content': prompt}])
            st.session_state['conversation_started'] = True
        else:
            # 后续对话，获取真实的对话历史（不包括欢迎消息）
            history = st.session_state['memory'].load_memory_variables({})
            chat_history = history.get('history', '')
            if chat_history:
                # 构建包含上下文的提示
                context_prompt = f"对话历史：{chat_history}\n当前问题：{prompt}"
                response = get_response([{'role': 'user', 'content': context_prompt}])
            else:
                response = get_response([{'role': 'user', 'content': prompt}])
        st.session_state['memory'].save_context(
            {"input": prompt},
            {"output": response}
        )
    # 7.展示机器人信息
    with st.chat_message('assistant'):
        st.write(response)
    #8.把用户消息加入到缓存中
    st.session_state['messages'].append({'role': 'assistant', 'content':response})

# 重置按钮
if st.sidebar.button("🔄 开始新对话"):
    st.session_state['memory'].clear()
    st.session_state['messages'] = [
        {'role': 'assistant', 'content': '好的，我们开始新的话题。有什么可以帮助您的？'}
    ]
    st.session_state['conversation_started'] = False
    st.rerun()