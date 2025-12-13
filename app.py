import streamlit as st
from dotenv import load_dotenv
import os
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

# 環境変数を読み込む
load_dotenv()

# LLMに質問を投げる関数
def get_llm_response(user_input: str, expert_type: str) -> str:
    """
    ユーザーの入力とエキスパートタイプに基づいてLLMから回答を取得する
    
    Args:
        user_input: ユーザーの入力テキスト
        expert_type: 選択された専門家のタイプ
        
    Returns:
        LLMからの回答テキスト
    """
    # 専門家タイプに応じてシステムメッセージを設定
    if expert_type == "プログラミング専門家":
        system_message = SystemMessage(content="""
あなたはプログラミングとソフトウェア開発の専門家です。
プログラミング言語、アルゴリズム、設計パターン、ベストプラクティスなど、
技術的な質問に対して正確で実践的なアドバイスを提供してください。
コード例を示す際は、わかりやすく説明を加えてください。
""")
    else:  # ビジネスコンサルタント
        system_message = SystemMessage(content="""
あなたは経験豊富なビジネスコンサルタントです。
戦略立案、マーケティング、経営、組織運営などのビジネス課題に対して、
実践的で具体的なアドバイスを提供してください。
データや事例を交えながら、わかりやすく説明してください。
""")
    
    # LLMモデルの初期化
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.7
    )
    
    # メッセージを作成
    messages = [
        system_message,
        HumanMessage(content=user_input)
    ]
    
    # LLMに問い合わせ
    response = llm.invoke(messages)
    
    return response.content


# Streamlitアプリのメイン部分
def main():
    # ページ設定
    st.set_page_config(
        page_title="AI専門家アシスタント",
        page_icon="🤖",
        layout="wide"
    )
    
    # タイトルと説明
    st.title("🤖 AI専門家アシスタント")
    st.markdown("""
    ### ようこそ！
    このアプリは、AIを活用した専門家アシスタントです。
    2つの専門分野から選択して、あなたの質問に答えます。
    
    ### 使い方
    1. **専門家を選択**: 下のラジオボタンから相談したい専門家を選んでください
    2. **質問を入力**: テキストボックスに質問や相談内容を入力してください
    3. **送信**: 「回答を取得」ボタンをクリックすると、AIが回答します
    
    ### 利用可能な専門家
    - **プログラミング専門家**: プログラミング、ソフトウェア開発、技術的な質問に対応
    - **ビジネスコンサルタント**: ビジネス戦略、マーケティング、経営に関する相談に対応
    """)
    
    st.divider()
    
    # 専門家タイプの選択
    expert_type = st.radio(
        "相談したい専門家を選択してください:",
        ["プログラミング専門家", "ビジネスコンサルタント"],
        horizontal=True
    )
    
    # 選択された専門家の説明を表示とプレースホルダーの設定
    if expert_type == "プログラミング専門家":
        st.info("💻 プログラミングとソフトウェア開発に関する質問をお答えします")
        placeholder_text = "例: Pythonで効率的なデータ処理を行う方法を教えてください"
    else:
        st.info("💼 ビジネス戦略や経営に関するアドバイスを提供します")
        placeholder_text = "例: 新規事業の立ち上げで注意すべきポイントを教えてください"
    
    # ユーザー入力フォーム
    user_input = st.text_area(
        "質問や相談内容を入力してください:",
        height=150,
        placeholder=placeholder_text
    )
    
    # 送信ボタン
    if st.button("回答を取得", type="primary"):
        if user_input.strip():
            # ローディング表示
            with st.spinner("AIが回答を生成中..."):
                try:
                    # LLMから回答を取得
                    response = get_llm_response(user_input, expert_type)
                    
                    # 回答を表示
                    st.success("回答:")
                    st.markdown(response)
                    
                except Exception as e:
                    st.error(f"エラーが発生しました: {str(e)}")
                    st.info("OPENAI_API_KEYが正しく設定されているか確認してください")
        else:
            st.warning("質問を入力してください")


if __name__ == "__main__":
    main()