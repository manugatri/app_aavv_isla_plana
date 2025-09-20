
from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3



app = Flask(__name__)
DATABASE = 'aavv_isla_plana.sqlite'

@app.route('/')
def index():
    return render_template('index.html')


def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

#@app.route('/buscar_socio', methods=['GET', 'POST'])
@app.route('/buscar_socio', methods=['GET', 'POST'])
def buscar_socio():
    conn = get_db_connection()
    socio = None
    pagos = []
    query = request.args.get('query')
    ver_id = request.args.get('ver_id')
    resultados = []
    forma_pago_dict = {fp['Id']: fp['FORMA_PAGO'] for fp in conn.execute('SELECT Id, FORMA_PAGO FROM forma_pago').fetchall()}
    # Diccionario para mostrar la descripción del código postal
    codigo_postal_dict = {cp['Id']: cp['CODIGO'] for cp in conn.execute('SELECT Id, CODIGO FROM codigos_postales').fetchall()}
    if ver_id:
        socio = conn.execute('SELECT * FROM socios WHERE Id = ?', (ver_id,)).fetchone()
        if socio:
            pagos = conn.execute('SELECT * FROM pagos WHERE ID_NUMERO_SOCIO = ?', (socio['Id'],)).fetchall()
            resultados.append({'socio': socio, 'pagos': pagos})
    elif query:
        query_normalizada = query.strip().lower()
        print(f"[DEBUG] Query normalizada: {query_normalizada}")
        socios = conn.execute('''
            SELECT * FROM socios WHERE 
            LOWER(TRIM(NOMBRE)) LIKE ? OR 
            LOWER(TRIM(APELLIDOS)) LIKE ? OR 
            LOWER(TRIM(NOMBRE) || ' ' || TRIM(APELLIDOS)) LIKE ?
        ''', (f'%{query_normalizada}%', f'%{query_normalizada}%', f'%{query_normalizada}%')).fetchall()
        print(f"[DEBUG] Resultados encontrados: {len(socios)}")
        for socio in socios:
            pagos = conn.execute('SELECT * FROM pagos WHERE ID_NUMERO_SOCIO = ?', (socio['Id'],)).fetchall()
            resultados.append({'socio': socio, 'pagos': pagos})
    # El POST solo aplica si hay un único socio seleccionado
    if request.method == 'POST' and resultados and len(resultados) == 1:
        fecha = request.form['FECHA']
        importe = request.form['IMPORTE']
        id_numero_socio = request.form['ID_NUMERO_SOCIO']
        conn.execute('INSERT INTO pagos (FECHA, IMPORTE, ID_NUMERO_SOCIO) VALUES (?, ?, ?)', (fecha, importe, id_numero_socio))
        conn.commit()
        pagos = conn.execute('SELECT * FROM pagos WHERE ID_NUMERO_SOCIO = ?', (resultados[0]['socio']['Id'],)).fetchall()
        resultados[0]['pagos'] = pagos
        flash('Pago insertado correctamente.')
    conn.close()
    return render_template('buscar_socio.html', resultados=resultados, query=query, forma_pago_dict=forma_pago_dict, codigo_postal_dict=codigo_postal_dict)




@app.route('/socios')
def socios():
    conn = get_db_connection()
    socios = conn.execute('SELECT * FROM socios').fetchall()
    # Diccionario para mostrar la descripción del código postal
    codigo_postal_dict = {cp['Id']: cp['CODIGO'] for cp in conn.execute('SELECT Id, CODIGO FROM codigos_postales').fetchall()}
    # Diccionario para mostrar la descripción de la forma de pago
    forma_pago_dict = {fp['Id']: fp['FORMA_PAGO'] for fp in conn.execute('SELECT Id, FORMA_PAGO FROM forma_pago').fetchall()}
    conn.close()
    return render_template('socios.html', socios=socios, codigo_postal_dict=codigo_postal_dict, forma_pago_dict=forma_pago_dict)

@app.route('/agregar', methods=['GET', 'POST'])
def agregar():
    conn = get_db_connection()
    forma_pagos = conn.execute('SELECT Id, FORMA_PAGO FROM forma_pago').fetchall()
    if request.method == 'POST':
        num_socio = request.form['NUMERO_SOCIO']
        nombre = request.form['NOMBRE']
        apellidos = request.form['APELLIDOS']
        dni = request.form['DNI']
        direccion = request.form['DIRECCION']
        poblacion = request.form['POBLACION']
        codigo_postal = request.form['CODIGO_POSTAL']
        telefono = request.form['TELEFONO']
        forma_pagp = request.form['FORMA_PAGP']
        fecha_alta = request.form['FECHA_ALTA']
        fecha_baja = request.form['FECHA_BAJA']
        email = request.form['email']
        en_alta = 1 if request.form.get('EN_ALTA') == '1' else 0
        conn.execute('INSERT INTO socios (NUMERO_SOCIO, NOMBRE, APELLIDOS, DNI, DIRECCION, POBLACION, CODIGO_POSTAL, TELEFONO, FORMA_PAGP, FECHA_ALTA, FECHA_BAJA, email, EN_ALTA) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)',
                     (num_socio, nombre, apellidos, dni, direccion, poblacion, codigo_postal, telefono, forma_pagp, fecha_alta, fecha_baja, email, en_alta))
        conn.commit()
        conn.close()
        return redirect(url_for('socios'))
    conn.close()
    return render_template('agregar.html', forma_pagos=forma_pagos)

@app.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    conn = get_db_connection()
    socio = conn.execute('SELECT * FROM socios WHERE Id = ?', (id,)).fetchone()
    forma_pagos = conn.execute('SELECT Id, FORMA_PAGO FROM forma_pago').fetchall()
    if request.method == 'POST':
        num_socio = request.form['NUMERO_SOCIO']
        nombre = request.form['NOMBRE']
        apellidos = request.form['APELLIDOS']
        dni = request.form['DNI']
        direccion = request.form['DIRECCION']
        poblacion = request.form['POBLACION']
        codigo_postal = request.form['CODIGO_POSTAL']
        telefono = request.form['TELEFONO']
        forma_pagp = request.form['FORMA_PAGP']
        fecha_alta = request.form['FECHA_ALTA']
        fecha_baja = request.form['FECHA_BAJA']
        email = request.form['email']
        en_alta = 1 if request.form.get('EN_ALTA') == '1' else 0
        conn.execute('UPDATE socios SET NUMERO_SOCIO=?, NOMBRE=?, APELLIDOS=?, DNI=?, DIRECCION=?, POBLACION=?, CODIGO_POSTAL=?, TELEFONO=?, FORMA_PAGP=?, FECHA_ALTA=?, FECHA_BAJA=?, email=?, EN_ALTA=? WHERE Id=?',
                     (num_socio, nombre, apellidos, dni, direccion, poblacion, codigo_postal, telefono, forma_pagp, fecha_alta, fecha_baja, email, en_alta, id))
        conn.commit()
        conn.close()
        return redirect(url_for('socios'))
    conn.close()
    return render_template('editar.html', socio=socio, forma_pagos=forma_pagos)


@app.route('/pagos_por_socio', methods=['GET'])
def pagos_por_socio():
    conn = get_db_connection()
    socios = conn.execute('SELECT Id, NUMERO_SOCIO, NOMBRE, APELLIDOS FROM socios').fetchall()
    pagos = None
    socio_nombre = None
    socio_id = request.args.get('socio_id')
    if socio_id:
        pagos = conn.execute('SELECT * FROM pagos WHERE ID_NUMERO_SOCIO = ?', (socio_id,)).fetchall()
        socio = conn.execute('SELECT NUMERO_SOCIO, NOMBRE, APELLIDOS FROM socios WHERE Id = ?', (socio_id,)).fetchone()
        if socio:
            socio_nombre = f"{socio['NUMERO_SOCIO']} - {socio['NOMBRE']} {socio['APELLIDOS']}"
    conn.close()
    return render_template('pagos_por_socio.html', socios=socios, pagos=pagos, socio_nombre=socio_nombre)

@app.route('/cuotas_vencidas')
def cuotas_vencidas():
    import datetime
    conn = get_db_connection()
    # Selecciona socios con al menos un pago
    socios = conn.execute('''
        SELECT s.Id, s.NUMERO_SOCIO, s.NOMBRE, s.APELLIDOS, s.TELEFONO, s.email
        FROM socios s
        JOIN pagos p ON s.Id = p.ID_NUMERO_SOCIO
        WHERE p.FECHA IS NOT NULL AND p.FECHA != ''
        GROUP BY s.Id, s.NUMERO_SOCIO, s.NOMBRE, s.APELLIDOS, s.TELEFONO, s.email
    ''').fetchall()
    socios_vencidos = []
    hoy = datetime.date.today()
    for socio in socios:
        pagos = conn.execute('SELECT FECHA, IMPORTE FROM pagos WHERE ID_NUMERO_SOCIO = ? AND FECHA IS NOT NULL AND FECHA != ""', (socio['Id'],)).fetchall()
        # Obtener la fecha más reciente correctamente
        fechas_validas = []
        for pago in pagos:
            try:
                fechas_validas.append(datetime.datetime.strptime(pago['FECHA'], '%d/%m/%Y').date())
            except Exception:
                continue
        if not fechas_validas:
            continue
        fecha_ultimo_pago = max(fechas_validas)
        dias = (hoy - fecha_ultimo_pago).days
        if dias > 365:
            socios_vencidos.append({
                'NUMERO_SOCIO': socio['NUMERO_SOCIO'],
                'NOMBRE': socio['NOMBRE'],
                'APELLIDOS': socio['APELLIDOS'],
                'TELEFONO': socio['TELEFONO'],
                'email': socio['email'],
                'FECHA_ULTIMO_PAGO': fecha_ultimo_pago.strftime('%d/%m/%Y'),
                'DIAS_DESDE_ULTIMO_PAGO': dias,
                'CUOTAS': pagos
            })
    # Ordenar por días desde el último pago descendente
    socios_vencidos.sort(key=lambda x: x['DIAS_DESDE_ULTIMO_PAGO'], reverse=True)
    conn.close()
    return render_template('cuotas_vencidas.html', socios=socios_vencidos)


# Ruta para cuotas cobradas por año
@app.route('/cuotas_por_anio', methods=['GET'])
def cuotas_por_anio():
    conn = get_db_connection()
    anio = request.args.get('anio')
    cuotas = []
    total = 0
    if anio:
        # Buscar cuotas cobradas en el año indicado (formato dd/mm/yyyy)
        cuotas = conn.execute('''
            SELECT s.NUMERO_SOCIO, s.NOMBRE, s.APELLIDOS, p.FECHA, p.IMPORTE
            FROM pagos p
            JOIN socios s ON s.Id = p.ID_NUMERO_SOCIO
            WHERE substr(p.FECHA, 7, 4) = ? AND p.FECHA IS NOT NULL AND p.FECHA != ""
            ORDER BY s.NUMERO_SOCIO ASC, p.FECHA ASC
        ''', (anio,)).fetchall()
        total = sum([cuota['IMPORTE'] for cuota in cuotas])
    conn.close()
    return render_template('cuotas_por_anio.html', anio=anio, cuotas=cuotas, total=total)

if __name__ == '__main__':
    app.run(debug=True)
