import json

params = {
    'symbol': '123456',
    'type': 'limit',
    'price': 123.4,
    'amount': 23
}

params_str = json.dumps(params)
print(params_str)

print('after json serialization')
print('type of params_str = {}, params_str = {}'.format(type(params_str), params))

original_params = json.loads(params_str)

print('after json deserialization')
print('type of original_params = {}, original_params = {}'.format(type(original_params), original_params))

## json.dumps() 这个函数，接受 Python 的基本数据类型，然后将其序列化为 string；

## json.loads() 这个函数，接受一个合法字符串，然后将其反序列化为 Python 的基本数据类型。