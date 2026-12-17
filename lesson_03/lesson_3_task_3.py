from address import Address
from mailing import Mailing

address_1 = Address('199406', 'Leningrad', 'Nakhimova', '15', '2')
address_2 = Address('312119', 'Moscow', 'Leninskiy ave', '165', '204')
cost_Len_to_Msc = 10
track_Len_to_Msc = '138722901'
mail1 = Mailing(
    to_address=address_2,
    from_address=address_1,
    cost=cost_Len_to_Msc,
    track=track_Len_to_Msc
)
print(
    f'Отправление {mail1.track} из {mail1.from_address.zip_code}, '
    f'{mail1.from_address.city},'
    f' {mail1.from_address.street}, {mail1.from_address.building_number} - '
    f'{mail1.from_address.apartment_number}'
    f' в {mail1.to_address.zip_code}, {mail1.to_address.city},'
    f' {mail1.to_address.street},'
    f' {mail1.to_address.building_number} - '
    f'{mail1.to_address.apartment_number}.'
    f' Стоимость {mail1.cost} рублей.'
)
