import re
import pymssql

def validar_pre_clockin(user_code):
    """
    Verifica si el usuario ya hizo Clock In en algun Work Order.
    Retorna True si existe un registro con TimeOn y TimeOff IS NULL.
    """
    try:
        conn = pymssql.connect(
            server='GUNDMAIN',
            user='mie',
            password='mie',
            database='GunderlinLive'
        )
        cursor = conn.cursor()

        # Obtener el UserPK
        cursor.execute("SELECT UserPK FROM [User] WHERE Code = %s", (user_code,))
        row = cursor.fetchone()
        if not row:
            return False

        user_pk = row[0]

        # Verificar si ya hay un Clock In activo para ese WO
        cursor.execute("""
            SELECT COUNT(*)
            FROM WorkOrderCollection
            WHERE EmployeeFK = %s
              AND TimeOn IS NOT NULL AND TimeOff IS NULL
        """, (user_pk))
        result = cursor.fetchone()

        cursor.close()
        conn.close()

        return result[0] > 0

    except Exception:
        return False


def validar_post_clockin(user_code, wo_number):
    """
        Verifica si el usuario ya hizo Clock In en el WO especificado.
        Retorna True si existe un registro con TimeOn y TimeOff IS NULL.
        """
    try:
        conn = pymssql.connect(
            server='GUNDMAIN',
            user='mie',
            password='mie',
            database='GunderlinLive'
        )
        cursor = conn.cursor()

        # Obtener el UserPK
        cursor.execute("SELECT UserPK FROM [User] WHERE Code = %s", (user_code,))
        row = cursor.fetchone()
        if not row:
            return False

        user_pk = row[0]

        # Verificar si ya hay un Clock In activo para ese WO
        cursor.execute("""
                SELECT COUNT(*)
                FROM WorkOrderCollection
                WHERE WorkOrderNumber = %s AND EmployeeFK = %s
                  AND TimeOn IS NOT NULL AND TimeOff IS NULL
            """, (wo_number, user_pk))
        result = cursor.fetchone()

        cursor.close()
        conn.close()

        if result[0] > 0:
            print(f"✅ YA ESTA CLOCK IN")
            return True
        else:
            print(f"✅ NO ESTA CLOCK IN")
            return False

    except Exception:
        return False

def validar_pre_clockout(user_code, wo):
    """
    Verifica si el usuario ya hizo Clock In en el Work Order que quiere hacer Clock Out.

    """
    try:
        conn = pymssql.connect(
            server='GUNDMAIN',
            user='mie',
            password='mie',
            database='GunderlinLive'
        )
        cursor = conn.cursor()

        # Obtener el UserPK
        cursor.execute("SELECT UserPK FROM [User] WHERE Code = %s", (user_code,))
        row = cursor.fetchone()
        if not row:
            return False

        user_pk = row[0]

        # Verificar si ya hay un Clock In activo para ese WO
        cursor.execute("""
            SELECT COUNT(*)
            FROM WorkOrderCollection
            WHERE EmployeeFK = %s AND WorkOrderNumber = %s
              AND TimeOn IS NOT NULL AND TimeOff IS NULL
        """, (user_pk, wo))
        result = cursor.fetchone()

        cursor.close()
        conn.close()

        if result[0] > 0:
            return True
        else:
            return False

    except Exception:
        return False

def validar_post_clockout(user_code, wo):
    """
    Verifica si el sistema hizo Clock Out correctamente.

    """
    try:
        conn = pymssql.connect(
            server='GUNDMAIN',
            user='mie',
            password='mie',
            database='GunderlinLive'
        )
        cursor = conn.cursor()

        # Obtener el UserPK
        cursor.execute("SELECT UserPK FROM [User] WHERE Code = %s", (user_code,))
        row = cursor.fetchone()
        if not row:
            return False

        user_pk = row[0]

        # Verificar si ya hay un Clock In activo para ese WO
        cursor.execute("""
            SELECT COUNT(*)
            FROM WorkOrderCollection
            WHERE EmployeeFK = %s AND WorkOrderNumber = %s
              AND TimeOn IS NOT NULL AND TimeOff IS NOT NULL
        """, (user_pk, wo))
        result = cursor.fetchone()

        cursor.close()
        conn.close()

        if result[0] > 0:
            return True
        else:
            return False

    except Exception:
        return False