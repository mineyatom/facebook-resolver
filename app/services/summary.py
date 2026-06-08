import asyncio
import os

from google import genai
from google.genai import types

GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

client = genai.Client()


async def generate_summary(text: str) -> str:
    if not text or len(text.strip()) < 20:
        return "內容過短或未擷取到文字，無法產生摘要。"

    prompt = f"""請將以下社群貼文內容，總結成「3點精煉的繁體中文重點摘要」。

格式要求：
1. [重點一]
2. [重點二]
3. [重點三]

請只輸出摘要，不要加入額外說明。

原始內容：
{text}
"""

    try:
        response = await asyncio.to_thread(
            client.models.generate_content,
            model=GEMINI_MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=0.3,
                max_output_tokens=300,
            ),
        )
        return response.text.strip()
    except Exception as e:
        return f"Gemini 摘要生成失敗: {str(e)}"
