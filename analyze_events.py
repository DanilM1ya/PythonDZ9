import pandas as pd
import matplotlib.pyplot as plt
import json

# Загрузка данных
with open('events.json', encoding='utf-8') as f:
    data = json.load(f)

#Создание DataFrame (данные это список, а не словарь)
df = pd.DataFrame(data)

#Анализ
print("Анализ событий ИБ:")
print(df['signature'].value_counts())

#Визуализация
plt.figure(figsize=(10, 6))
df['signature'].value_counts().plot(kind='bar')
plt.title('Распределение типов событий информационной безопасности')
plt.xlabel('Тип события')
plt.ylabel('Количество')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('events_analysis.png')
plt.show()
print("График сохранен как events_analysis.png")