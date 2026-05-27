# Лямбда, которая возвращает длину строки
by_length = lambda text: len(text)


texts = ["AI", "Python", "RAG", "LangChain", "lambda"]

sorted_texts = sorted(texts, key=by_length)

print(sorted_texts)