#khdmdcmmm
distancia_metro = float(input('Digite uma distância em Metros: '))
distancia_decimetro = distancia_metro * 10
distancia_centimetro = distancia_metro * 100
distancia_milimetro = distancia_metro * 1000
distancia_decametro = distancia_metro / 10
distancia_hectometro = distancia_metro / 100
distancia_kilometro = distancia_metro / 1000

print(f'A distância {distancia_metro}m corresponde a:\n{distancia_decimetro}dm\n{distancia_centimetro}cm\n{distancia_milimetro}mm\n{distancia_decametro}Dam\n{distancia_hectometro}Hm\n{distancia_kilometro}Km')