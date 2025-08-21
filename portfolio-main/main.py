#Импорт
from flask import Flask, render_template,request, redirect



app = Flask(__name__)

#Запуск страницы с контентом
@app.route('/')
def index():
    return render_template('index.html')


#Динамичные скиллы
@app.route('/', methods=['POST'])
def process_form():
    button_python = request.form.get('button_python'),
    button_telegramm = request.form.get('button_telegramm'),
    return render_template('index.html', button_python=button_python, button_telegramm=button_telegramm)


#Результаты формы
@app.route('/submit', methods=['POST'])
def submit_form():
    #Создай переменные для сбора информации
    name = request.form['name']
    email = request.form['email']
    f = open('comment.txt', mode = "a")
    f.write(name + '\n')
    f.write(email + '\n')
    f.close
    # здесь вы можете сохранить данные или отправить их по электронной почте
    return render_template('checking_comment.html', 
                           #Помести переменные
                            name = name,
                            email = email,
                           )


if __name__ == "__main__":
    app.run(debug=True)