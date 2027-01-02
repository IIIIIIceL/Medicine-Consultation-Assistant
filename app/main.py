from app.agent import run_agent
from app.memory import SessionMemory


def main() -> None:
    memories = SessionMemory()
    print("欢迎使用智能用药咨询助手！")
    while True:
        user_input = input("用户：").strip()
        if user_input.lower() in ["退出", "exit", "quit"]:
            print("感谢使用，再见！")
            break
        if not user_input:
            print("请输入您的用药问题，或输入 '退出' 结束咨询。")
            continue
        try:
            answer = run_agent(user_input, memories)
            print("智能用药咨询助手：", answer)
            memories.add(user_input, answer)
        except ValueError as e:
            print(f"处理错误:{e}")



if __name__ == "__main__":
    main()
