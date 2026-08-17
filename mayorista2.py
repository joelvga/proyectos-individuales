
import time

ROJO = '\033[31m'
VERDE = '\033[32m'
AMARILLO = '\033[33m'
AZUL = '\033[34m'
MORADO = '\033[35m'
CELESTE = '\033[36m'

inventario_mayorista = {
    "Almacen_Seco": {
        "Arroz blanco largo fino 1kg": 1200.0,
        "Arroz doble carolina 1kg": 1800.0,
        "Arroz integral 1kg": 1500.0,
        "Arroz parboil 1kg": 1400.0,
        "Arroz para sushi 1kg": 3200.0,
        "Lentejas secas 500g": 1100.0,
        "Lentejas en conserva lata": 850.0,
        "Garbanzos secos 500g": 1300.0,
        "Garbanzos en conserva lata": 900.0,
        "Porotos negros 500g": 1400.0,
        "Porotos alubia 500g": 1500.0,
        "Arvejas partidas 500g": 950.0,
        "Arvejas en conserva lata": 650.0,
        "Tallarines Spaghettis 500g": 900.0,
        "Fideos tirabuzon 500g": 900.0,
        "Fideos moñito 500g": 1050.0,
        "Fideos para sopa cabellos de angel 500g": 850.0,
        "Ravioles secos paquete 500g": 1600.0,
        "Ñoquis de paquete 500g": 1400.0,
        "Lasaña en laminas 400g": 2100.0,
        "Puré de tomate 520g": 700.0,
        "Tomate triturado botella 1L": 1500.0,
        "Tomate entero pelado lata": 950.0,
        "Salsa de tomate lista pomarola 340g": 850.0,
        "Salsa de tomate filetto 340g": 850.0,
        "Salsa de tomate para pizza 340g": 850.0,
        "Extracto de tomate lata chica": 600.0,
        "Harina de trigo 000 1kg": 750.0,
        "Harina de trigo 0000 1kg": 950.0,
        "Harina leudante 1kg": 1100.0,
        "Harina integral 1kg": 1200.0,
        "Harina de maiz Polenta 500g": 800.0,
        "Fecula de maiz Maizena 250g": 1100.0,
        "Harina de avena 500g": 1400.0,
        "Harina de arroz 500g": 1300.0,
        "Premezcla para bizcochuelo vainilla": 2200.0,
        "Premezcla para bizcochuelo chocolate": 2400.0,
        "Polvo para hornear 100g": 950.0,
        "Levadura seca en sobre 10g": 350.0,
        "Esencia de vainilla 100ml": 800.0,
        "Coco rallado 100g": 1300.0,
        "Chispas de chocolate reposteria 500g": 3800.0,
        "Chocolate para taza cobertura 150g": 1600.0,
        "Gelatina sin sabor sobre 20g": 600.0,
        "Azucar impalpable 250g": 900.0,
        "Aceite de girasol botella 1.5L": 2100.0,
        "Aceite de girasol bidon 5L": 6500.0,
        "Aceite de soja 900ml": 1400.0,
        "Aceite de maiz 1.5L": 2800.0,
        "Aceite de oliva virgen extra 500ml": 7500.0,
        "Vinagre de alcohol 1L": 800.0,
        "Vinagre de manzana 1L": 1100.0,
        "Aceto balsamico 250ml": 1800.0,
        "Sal fina de mesa 500g": 500.0,
        "Sal gruesa 1kg": 700.0,
        "Sal entrefina asado 1kg": 900.0,
        "Pimienta negra molida 50g": 1200.0,
        "Oregano seco 50g": 800.0,
        "Aji molido 50g": 850.0,
        "Pimenton dulce 50g": 950.0,
        "Provenzal ajo y perejil 50g": 900.0,
        "Laurel en hojas 20g": 500.0,
        "Caldo de verdura en cubos x12": 1100.0,
        "Caldo de carne en cubos x12": 1100.0,
        "Mayonesa clasica  950g": 2300.0,
        "Mayonesa light  950g": 2500.0,
        "Mostaza clasica 250g": 900.0,
        "Salsa ketchup  400g": 1300.0,
        "Salsa de soja 250ml": 1500.0,
        "Salsa barbacoa 400g": 1800.0
    },
    "Desayuno_y_Merienda": {
        "Cafe torrado molido 500g": 4500.0,
        "Cafe tostado molido sin azucar 250g": 5200.0,
        "Cafe instantaneo clasico frasco 170g": 4800.0,
        "Cafe en capsulas compatibles Nespresso x10": 4200.0,
        "Yerba mate clasica con palo 1kg": 3200.0,
        "Yerba mate sin palo 1kg": 3900.0,
        "Yerba mate saborizada limon 500g": 2100.0,
        "Te negro en saquitos x50": 1100.0,
        "Te verde en saquitos x20": 800.0,
        "Te de manzanilla x20": 750.0,
        "Te de hierbas x20": 700.0,
        "Te de romero x20": 700.0,
        "Te de canela x20": 700.0,
        "Te de jengibre x20": 700.0,
        "Te de limon x20": 700.0,
        "Mate cocido en saquitos x50": 1150.0,
        "Cacao en polvo Nesquik 360g": 1900.0,
        "Cacao amargo en polvo 100g": 1500.0,
        "Azucar blanco comun 1kg": 900.0,
        "Azucar mascabo 500g": 1400.0,
        "Edulcorante liquido sucralosa 200ml": 1200.0,
        "Edulcorante en sobres x100": 1800.0,
        "Galletitas de agua pack x3": 1300.0,
        "Galletitas de salvado pack x3": 1500.0,
        "Galletitas dulces de vainilla 400g": 1100.0,
        "Galletitas dulces de chocolate 400g": 1250.0,
        "Galletitas tipo Oreo 117g": 950.0,
        "Galletitas chocolinas 100g": 1200.0,
        "Pepas con batata 500g": 1400.0,
        "Pepas con membrillo 500g": 1400.0,
        "Bizcochitos de grasa 200g": 800.0,
        "Bizcochitos dulces 200g": 850.0,
        "Magdalenas de vainilla x12": 1500.0,
        "Magdalenas con dulce de leche x12": 1600.0,
        "Budin de vainilla 400g": 1800.0,
        "Budin de chocolate 400g": 1900.0,
        "Budin marmolado 400g": 2000.0,
        "Pan de molde lactal blanco chico": 1700.0,
        "Pan de molde lactal integral grande": 2500.0,
        "Pan para hamburguesas x4": 1100.0,
        "Pan para panchos x6": 1100.0,
        "Tostadas de arroz sin TACC": 1200.0,
        "Dulce de leche clasico pote 400g": 1400.0,
        "Dulce de leche repostero pote 1kg": 3100.0,
        "Crema de avellanas Nutella 350g": 6500.0,
        "Mermelada de durazno frasco 390g": 1300.0,
        "Mermelada de frutilla frasco 390g": 1600.0,
        "Miel de abejas pura 500g": 2800.0,
        "Manteca de mani 300g": 1900.0,
        "Copos de maiz azucarados 500g": 1800.0,
        "Cereales de chocolate anillitos 500g": 2200.0,
        "Avena arrollada tradicional 500g": 1100.0,
        "Granola con frutos secos 500g": 2900.0
    },
    "Bebidas": {
        "Agua mineral sin gas 1.5L": 750.0,
        "Agua mineral sin gas bidon 6L": 2200.0,
        "Agua mineral con gas 1.5L": 800.0,
        "Soda en sifon descartable 1.5L": 950.0,
        "Agua saborizada de manzana sin gas 1.5L": 1100.0,
        "Gaseosa Coca-Cola Original 2.25L": 2600.0,
        "Gaseosa Coca-Cola Zero 2.25L": 2600.0,
        "Gaseosa Sprite 2.25L": 2400.0,
        "Gaseosa Fanta Naranja 2.25L": 2400.0,
        "Gaseosa Pepsi 2.25L": 2200.0,
        "Gaseosa Seven Up 2.25L": 2200.0,
        "Gaseosa tonica Schweppes 1.5L": 1500.0,
        "Gaseosa pomelo Paso de los Toros 1.5L": 1400.0,
        "Jugo listo de naranja en carton Baggio 1L": 1100.0,
        "Jugo listo multifruta Baggio 1L": 1100.0,
        "Bebida isotonica Gatorade manzana 500ml": 1200.0,
        "Bebida energizante Red Bull lata 250ml": 1600.0,
        "Bebida energizante Monster lata 473ml": 1800.0,
        "Cerveza rubia en lata 473ml": 1100.0,
        "Cerveza rubia botella retornable 1L": 1800.0,
        "Cerveza negra Stout lata 473ml": 1300.0,
        "Cerveza IPA lata 473ml": 1500.0,
        "Vino tinto Malbec de mesa 750ml": 2500.0,
        "Vino tinto Cabernet Sauvignon Reserva 750ml": 4800.0,
        "Vino blanco Chardonnay 750ml": 2400.0,
        "Vino blanco Dulce Natural 750ml": 2600.0,
        "Espumante Extra Brut 750ml": 4500.0,
        "Sidra de manzana en botella 710ml": 1800.0,
        "Fernet Branca 750ml": 8500.0,
        "Aperitivo Campari 750ml": 5200.0,
        "Vermut Gancia 950ml": 3100.0,
        "Vodka clasico 750ml": 3800.0,
        "Gin clasico 750ml": 4500.0,
        "Ron blanco 750ml": 4900.0,
        "Whisky escocés blend 750ml": 9500.0,
        "Licor de cafe 690ml": 4800.0
    },
    "Lacteos_y_Frios": {
        "Leche entera sachet 1L": 950.0,
        "Leche descremada sachet 1L": 950.0,
        "Leche entera carton Larga Vida 1L": 1300.0,
        "Leche descremada carton Larga Vida 1L": 1300.0,
        "Leche en polvo entera bolsa 400g": 3200.0,
        "Leche chocolatada carton 1L": 1900.0,
        "Crema de leche para cocinar 200g": 1400.0,
        "Crema de leche doble para batir 360g": 2400.0,
        "Yogur entero firme vainilla 190g": 800.0,
        "Yogur bebible entero frutilla sachet 1L": 1800.0,
        "Yogur bebible entero durazno sachet 1L": 1800.0,
        "Yogur bebible descremado natural sachet 1L": 1700.0,
        "Yogur bebible descremado frutilla sachet 1L": 1700.0,
        "Yogur bebible descremado durazno sachet 1L": 1700.0,
        "Yogur con copos de cereal copita": 1100.0,
        "Yogur con frutas y cereales copita": 1200.0,
        "Yogur con rocklets de chocolate copita": 1300.0,
        "Serenito con rocklets de chocolate 120g": 850.0,
        "Serenito con dulce de leche 120g": 850.0,
        "Arroz con leche 120g": 800.0,
        "Arroz con leche y dulce de leche 120g": 850.0,
        "Arroz con leche y chocolate 120g": 850.0,
        "Postre lacteo dulce de leche 120g": 850.0,
        "Flan con caramelo listo 120g": 800.0,
        "Flan con dulce de leche 120g": 850.0,
        "Queso cremoso por kg": 6500.0,
        "Queso muzzarella barra por kg": 7800.0,
        "Queso Pategras semiduro por kg": 9500.0,
        "Queso Reggianito para rallar por kg": 11500.0,
        "Queso azul Roquefort 100g": 1800.0,
        "Queso rallado en sobrecito 40g": 850.0,
        "Queso crema clasico pote 290g": 1900.0,
        "Queso crema light pote 290g": 2000.0,
        "Ricotta fresca 500g": 1800.0,
        "Jamón cocido feteado 100g": 1100.0,
        "Jamón crudo feteado 100g": 1900.0,
        "Paleta sandwich feteada 100g": 750.0,
        "Mortadela con pistachos feteada 100g": 850.0,
        "Salamin picado fino unidad": 1200.0,
        "Panceta ahumada feteada 100g": 1600.0,
        "Salchichas tipo viena paquete x6": 850.0,
        "Salchichas tipo viena paquete x12": 1600.0,
        "Manteca de primera calidad 200g": 1500.0,
        "Margarina vegetal para cocinar 200g": 900.0
    },
    "Carniceria_y_Congelados": {
        "Asado de tira por kg": 7500.0,
        "Vacio por kg": 8500.0,
        "Matambre vacuno por kg": 8200.0,
        "Nalga para milanesas por kg": 8900.0,
        "Bola de lomo por kg": 8400.0,
        "Peceto por kg": 9800.0,
        "Lomo vacuno solomillo por kg": 11500.0,
        "Carne picada comun por kg": 4800.0,
        "Carne picada especial por kg": 6800.0,
        "Osobuco por kg": 3800.0,
        "Roast beef aguja por kg": 6200.0,
        "Pechuga de pollo fresca por kg": 4500.0,
        "Pata y muslo de pollo por kg": 2600.0,
        "Pollo entero congelado por kg": 2400.0,
        "Milanesas de pollo preparadas por kg": 4800.0,
        "Milanesas de carne preparadas por kg": 6800.0,
        "Supremas de pollo congeladas por kg": 5800.0,
        "Bondiola de cerdo por kg": 6500.0,
        "Chorizo de cerdo fresco por kg": 4800.0,
        "Morcilla comun por kg": 3800.0,
        "Filet de merluza congelado por kg": 6200.0,
        "Lomos de atun al natural lata": 1900.0,
        "Lomos de atun en aceite lata": 1950.0,
        "Caballa en aceite lata grande": 2400.0,
        "Sardinas en aceite lata": 1300.0,
        "Hamburguesas de carne caja x12": 4500.0,
        "Medallones de pollo Nuggets 1kg": 4900.0,
        "Papas fritas congeladas baston 1kg": 2800.0,
        "Pizzas congeladas de muzzarella": 2900.0,
        "Empanadas congeladas de carne x6": 2500.0,
        "Empanadas congeladas de pollo x6": 2600.0,
        "Empanadas congeladas de verdura x6": 2400.0,
        "Empanadas congeladas de jamon y queso x6": 2700.0,
        "Helado de crema pote 3L": 5500.0,
        "Helado palito de agua caja x24": 3200.0,
        "Helado palito de crema caja x24": 4200.0,
        "Cucurucho de helado de crema caja x24": 4500.0

    },
    "Limpieza": {
        "Jabon liquido para ropa baja espuma 3L": 5200.0,
        "Jabon liquido para ropa bidon 5L": 7900.0,
        "Jabon en polvo para ropa bolsa 3kg": 4800.0,
        "Jabon blanco en pan para lavar": 650.0,
        "Suavizante para ropa clasico celeste 3L": 3800.0,
        "Quitamanchas liquido botella 1L": 1900.0,
        "Detergente lavavajillas concentrado 500ml": 1300.0,
        "Pastillas para lavavajillas automatico x15": 4800.0,
        "Desengrasante de cocina en gatillo 500ml": 1800.0,
        "Limpiador en crema multiuso Cif 750g": 1900.0,
        "Lavandina comun concentrada botella 2L": 1400.0,
        "Lavandina aditivada con fragancia 2L": 1600.0,
        "Desinfectante liquido pisos lavanda 900ml": 1100.0,
        "Desinfectante pisos pino bidon 5L": 3800.0,
        "Limpiavidrios en gatillo 500ml": 1400.0,
        "Lustramuebles en aerosol 360ml": 1700.0,
        "Desinfectante ambientes aerosol Lysoform": 2200.0,
        "Aromatizante de ambientes aerosol repuesto": 1500.0,
        "Esponja de cocina doble uso pack x3": 950.0,
        "Esponja de alambre de acero pack x2": 600.0,
        "Pano amarillo multiuso pack x3": 1100.0,
        "Trapo de piso de algodon gris": 850.0,
        "Bolsas de residuos familiares 50x65 x10": 750.0,
        "Bolsas de consorcio reforzadas 80x100 x10": 1400.0,
        "Escoba de cerda plastica sin palo": 1800.0,
        "Palo de escoba de madera plastificado": 900.0,
        "Guantes de latex para limpieza par": 1100.0
    },
    "Perfumeria_y_Cuidado_Personal": {
        "Shampoo para cabello normal 1L": 2900.0,
        "Shampoo anticaspa 400ml": 3800.0,
        "Acondicionador para cabello normal 1L": 2900.0,
        "Crema para peinar anti-frizz 300ml": 1900.0,
        "Jabon de tocador en barra clasico pack x3": 1800.0,
        "Jabon de tocador liquido repuesto 250ml": 1200.0,
        "Desodorante corporal aerosol masculino 150ml": 2200.0,
        "Desodorante corporal aerosol femenino 150ml": 2200.0,
        "Desodorante roll-on antitranspirante 50ml": 1400.0,
        "Talco desodorante para pies 120g": 1600.0,
        "Crema corporal hidratante familiar 400ml": 3500.0,
        "Crema dental con fluor clasica Colgate 90g": 1300.0,
        "Crema dental blanqueadora 90g": 1800.0,
        "Cepillo de dientes cerdas medias": 1100.0,
        "Enjuague bucal antiseptico menta 500ml": 3100.0,
        "Hilo dental encerado 50m": 1200.0,
        "Papel higienico hoja simple x4 rollos 30m": 1100.0,
        "Papel higienico hoja doble x4 rollos": 1800.0,
        "Rollo de cocina paquete x3 rollos": 1200.0,
        "Servilletas de papel de mesa paquete x80": 650.0,
        "Algodon hidrofilo en rollo 150g": 1400.0,
        "Hisopos de algodon caja x100": 950.0,
        "Toallitas femeninas anatomicas con alas x8": 1100.0,
        "Protectores diarios clasicos x20": 1300.0,
        "Tampones con aplicador medio x8": 1600.0,
        "Panales descartables bebes Talle G x40": 8500.0,
        "Toallitas humedas para bebes pack x50": 1800.0,
        "Maquina de afeitar descartable pack x3": 1300.0,
        "Espuma de afeitar piel sensible 200ml": 2500.0
    },
    "Golosinas_y_Snacks": {
        "Alfajor dulce de leche chocolate negro": 650.0,
        "Alfajor dulce de leche chocolate blanco": 650.0,
        "Chocolate con leche en barra 100g": 1800.0,
        "Chocolate con mani Shot 35g": 750.0,
        "Chocolate con leche en barra 100g": 1800.0,
        "Chocolate con almendras en barra 100g": 2000.0,
        "Chicles de menta sin azucar Beldent/Topline": 450.0,
        "Chicles de frutas sin azucar Beldent/Topline": 450.0,
        "Chicles frutales con azucar pack x10": 800.0,
        "Chupetines de fruta rellenos de chicle bolsa x24": 2200.0,
        "Caramelos masticables de frutas bolsa x500g": 2800.0,
        "Papas fritas clasicas de copetin bolsa 250g": 1900.0,
        "Papas fritas saborizadas asado bolsa 250g": 2100.0,
        "Papas fritas pringles sabor original tubo 124g": 3100.0,
        "Papas fritas pringles sabor cheddar y crema tubo 124g": 3200.0,
        "Palitos salados tradicionales bolsa 250g": 1100.0,
        "Mani salado de copetin bolsa 250g": 1300.0,
        "Chizitos snacks de maiz bolsa 250g": 1400.0,
        "Chizitos de colores bolsa 250g": 1500.0,
        "Pochoclos dulces de microondas bolsa 100g": 750.0,
        "Nacho chips de maiz Doritos 150g": 1800.0
    },
    "Bazar_y_Mascotas": {
        "Vasos descartables plastico pack x100": 1900.0,
        "Platos descartables plastico pack x10": 950.0,
        "Cubiertos plastico tenedores pack x50": 1400.0,
        "Papel aluminio de cocina rollo 5m": 1100.0,
        "Film de PVC autoadherente rollo 15m": 950.0,
        "Fosforos de madera paquete x10 cajas": 1500.0,
        "Encendedor de bolsillo Bic": 1100.0,
        "Pilas alcalinas AA blister x4": 2800.0,
        "Pilas alcalinas AAA blister x4": 2800.0,
        "Alimento balanceado perro adulto bolsa 15kg": 18500.0,
        "Alimento balanceado perro cachorro bolsa 3kg": 5200.0,
        "Alimento humedo para perro sobre pouch": 750.0,
        "Alimento balanceado gato adulto bolsa 3kg": 5800.0,
        "Alimento humedo para gato sobre pouch": 750.0,
        "Piedras sanitarias para gatos bolsa 4kg": 1600.0,
        "Juguetes para mascotas pelotas de goma": 1200.0,
        "Cama para mascotas mediana": 4500.0,
        "Rascador para gatos mediano": 3800.0,
        "Pelotas de beisbol de goma para mascotas": 1200.0
    }
}


secciones = list(inventario_mayorista.keys())

print(f" {AZUL} Bienvenido al sistema de inventario del mayorista.")
time.sleep(1)
print(f" {VERDE}Secciones disponibles:{AMARILLO}")
for i, seccion in enumerate(secciones, 1):
  nombre_limpio = seccion.replace("_", " ")
  print(f" {i}. {nombre_limpio}")
  time.sleep(1)
opcion = int(input(f" {MORADO}Selecciona el Número de una sección.  (ej: 1= Almacen seco): ")) - 1 

if 0 <= opcion < len(secciones):
    seccion_seleccionada = secciones[opcion]
    nombre_limpio = seccion_seleccionada.replace("_", " ")
    productos = inventario_mayorista[seccion_seleccionada]

    print(f"\n{VERDE}Sección elegida: {nombre_limpio}{AMARILLO}")
    print(" 1. Ver todos los productos")
    print(" 2. Buscar un producto específico")
    
    opcion = input(f"{MORADO}¿Qué deseas hacer? (1 o 2): ").strip()
    
    if opcion == "1":
        print(f"\n{VERDE}--- Productos en {nombre_limpio} ---{AMARILLO}")
        for i, (producto, precio) in enumerate(productos.items(), 1):
            print(f" {i}. {producto} - ${precio:.2f}")
            time.sleep(1)

    elif opcion == "2":
         busqueda = input(f"\n{MORADO}Ingresa el nombre del producto que buscas: ").strip().lower()
         encontrado = False

         print(f"\n{AZUL}---Resultados de la búsqueda---: ")
         for producto, precio in productos.items():
            if busqueda in producto.lower():
              print(f"\n{VERDE}--Producto encontrado: | {AZUL} Precio: ${precio:.2f}")
              encontrado = True

         if not encontrado:
          print(f"\n{ROJO}Lo siento, ese producto no está en la sección {nombre_limpio}.")

    else:
      print(f"\n{ROJO}Opción inválida.")

else:
    print(f"\n{ROJO}Opción inválida. Por favor, selecciona un número de sección válido.")

print(f"\n{CELESTE} Gracias por usar el sistema de inventario del mayorista. ¡¡Hasta luego!!{AMARILLO} 🖐️🖐️ ")          

