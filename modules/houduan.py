import ollama

client = ollama.Client(host="http://192.168.88.100:11434")


def get_response(prompt):
    response = client.chat(model='deepseek-r1:1.5b', messages=prompt[-10:])

    return response['message']['content']


if __name__ == '__main__':
    print(get_response('你好'))
