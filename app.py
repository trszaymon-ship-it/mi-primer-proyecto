from flask import Flask # type: ignorep

app=Flask(__name__)

@app.route('/')
def main (): 
    return  "mensage  bienvenidos a mi primera app de python, aca lo que van a ver es el como fuy haciendo mi app paso a paso y mucho  mas del codigo"
    



if __name__ == '__main__':

  app.run(debug=True)

