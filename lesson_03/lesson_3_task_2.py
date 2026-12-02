from smartphone import Smartphone

smartphone1 = Smartphone('Motorolla', 'Razr', '+79119111111')
smartphone2 = Smartphone('Motorolla', 'Signature', '+79119000000')
smartphone3 = Smartphone('Huawei', 'Pura', '+79119999999')
smartphone4 = Smartphone('Huawei', 'Nova', '+79118888888')
smartphone5 = Smartphone('Samsung', 'Galaxy', '+79119112222')
catalog = [smartphone1, smartphone2, smartphone3, smartphone4, smartphone5]
for phone in catalog:
    print(
        f'{phone.phone_brand} - {phone.phone_model}.'
        f' {phone.phone_number}'
    )
