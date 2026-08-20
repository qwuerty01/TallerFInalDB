from sqlalchemy import Column, Integer, String, create_engine, text
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import declarative_base, sessionmaker

USUARIO = "root"
PASSWORD = "1019842206"
DB = "TallerFinalDB"
HOST = "localhost"
PORT = 3306

DB_URL = f"mysql+pymysql://{USUARIO}:{PASSWORD}@{HOST}:{PORT}/{DB}"

engine = create_engine(DB_URL, pool_pre_ping=True, echo=True)

Base = declarative_base()


def conectar():
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        print("Conexion exitosa")
        return True
    except OperationalError as e:
        print("Ocurrio un error")
        codigo_error = e.orig.args[0] if e.orig.args else None

        if codigo_error == 1045:
            print("Usuario o  contraseña incorrectos")

        if codigo_error == 1049:
            print(f"Base de datos {DB} no existe")

        return False


conectar()


class Vehiculo(Base):
    __tablename__ = "vehiculos"
    placa = Column(String(10), primary_key=True)

    color = Column(String(200), nullable=False)
    marca = Column(String(120))
    modelo = Column(String(100))
    ano = Column(Integer)
    precio = Column(Integer)
    kilometraje = Column(Integer)
    tipo_combustible = Column(String(30))
    transmision = Column(String(30))
    estado = Column(String(30))


Base.metadata.create_all(engine)

SessionFactory = sessionmaker(bind=engine)
session_vehiculo = SessionFactory()

while True:
    print("\n--- VEHICULOS ---")
    print("1. Listar vehiculos")
    print("2. Agregar vehiculo")
    print("3. Cambiar color de un vehiculo")
    print("4. Borrar vehiculo")
    print("5. Listar vehiculos por marca")
    print("6. Salir")
    opcion = input("Opcion: ")

    if opcion == "1":
        vehiculos = session_vehiculo.query(Vehiculo).all()
        print("Vehiculos existentes: ")
        for vehiculo in vehiculos:
            print(
                f"Placa: {vehiculo.placa}, Color: {vehiculo.color}, Marca: {vehiculo.marca}, Modelo: {vehiculo.modelo} \n"
            )

    if opcion == "2":
        placa_vehiculo = input("Escriba placa: ")
        color_vehiculo = input("Escriba color: ")
        marca_vehiculo = input("Escriba marca: ")
        modelo_vehiculo = input("Escriba modelo: ")
        ano_vehiculo = int(input("Escriba año: "))
        precio_vehiculo = int(input("Escriba precio: "))
        kilometraje_vehiculo = int(input("Escriba kilometraje: "))
        tipo_combustible_vehiculo = input("Escriba tipo de combustible: ")
        transmision_vehiculo = input("Escriba transmisión: ")
        estado_vehiculo = input("Escriba estado (Disponible, Reservado o Vendido): ")
        while estado_vehiculo not in ("Disponible", "Reservado", "Vendido"):
            print("Estado no valido")
            estado_vehiculo = input(
                "Escriba estado (Disponible, Reservado o Vendido): "
            )
        vehiculo = Vehiculo(
            placa=placa_vehiculo,
            color=color_vehiculo,
            marca=marca_vehiculo,
            modelo=modelo_vehiculo,
            ano=ano_vehiculo,
            precio=precio_vehiculo,
            kilometraje=kilometraje_vehiculo,
            tipo_combustible=tipo_combustible_vehiculo,
            transmision=transmision_vehiculo,
            estado=estado_vehiculo,
        )

        session_vehiculo.add(vehiculo)
        session_vehiculo.commit()

        print("Vehiculo guardado!")

    if opcion == "3":
        placa_filtro = input("Buscar vehiculo por placa:")
        vehiculo_encontrado = (
            session_vehiculo.query(Vehiculo).filter_by(placa=placa_filtro).first()
        )

        if not vehiculo_encontrado:
            print("Vehiculo no encontrado")
        else:
            print("Vehiculo encontrado: ", vehiculo_encontrado.modelo)
            vehiculo_encontrado.color = input("Escriba nuevo color:")
            session_vehiculo.commit()
            print("Color actualizado")

    if opcion == "4":
        placa_para_borrar = input("Placa de vehiculo para borrar:")
        vehiculo_para_borrar = (
            session_vehiculo.query(Vehiculo)
            .filter(Vehiculo.placa == placa_para_borrar)
            .first()
        )

        if not vehiculo_para_borrar:
            print("Vehiculo para borrar no encontrado")
        else:
            session_vehiculo.delete(vehiculo_para_borrar)
            session_vehiculo.commit()
            print("Vehiculo borrado")

    if opcion == "5":
        marca_filtro = input("Ingrese la marca del vehiculo:")
        vehiculos_filtrados = (
            session_vehiculo.query(Vehiculo).filter_by(marca=marca_filtro).all()
        )

        if not vehiculos_filtrados:
            print("No se encontraron vehiculos de esa marca")
        else:
            print(f"Vehiculos de la marca {marca_filtro}:")
            for vehiculo in vehiculos_filtrados:
                print(
                    f"Placa: {vehiculo.placa}, Color: {vehiculo.color}, Modelo: {vehiculo.modelo} \n"
                )

    if opcion == "6":
        session_vehiculo.close()
        print("Adios")
        break
