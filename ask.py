import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


def main() -> None:
    clinic_info = Path("data/clinic_info.md").read_text(encoding="utf-8")
    client = OpenAI(
        api_key=os.environ["LLM_API_KEY"],
        base_url=os.environ.get("LLM_BASE_URL"),
    )
    model = os.environ.get("LLM_MODEL", "gemini-2.5-flash")
    question = input("اكتب سؤالك للعيادة: ").strip()
    if not question:
        print("مفيش سؤال.")
        return

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": f"جاوب من المعلومات دي فقط ولو مش موجودة قول 'مش عارف':\n\n{clinic_info}",
            },
            {"role": "user", "content": question},
        ],
    )
    print(response.choices[0].message.content)


if __name__ == "__main__":
    main()
