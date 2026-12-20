def ai_review(data, result, api_key):
    try:
        from google import genai
        client=genai.Client(api_key=api_key)
        prompt=f'''Act as a packaging design assistant. Review these inputs and heuristic results. Do not claim regulatory compliance or safety approval; state uncertainty. Recommend practical packaging tests and material considerations. Data: {data}. Results: {result}. Return a concise review with key concern, three recommendations and validation tests.'''
        response=client.models.generate_content(model='gemini-2.0-flash',contents=prompt)
        return response.text or 'No AI review returned.'
    except Exception as exc:
        return f'AI review unavailable: {exc}. The rule-based assessment remains available.'
