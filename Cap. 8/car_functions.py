def make_car(name_car, model_car, **car_info):
        """ Cria um dicionário para armazenar informações osbre um carro. """
        car = {}
        car['name_car'] = name_car
        car['model_car'] = model_car
        for key, value in car_info.items():
                car[key] = value
        return car