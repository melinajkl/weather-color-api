from connection import get_connection

def request_scheme(time_of_day, day_type, weather):
    # Normalize inputs
    time_of_day = time_of_day.lower()
    day_type = day_type.lower()
    weather = weather.lower()

    key = f"{time_of_day}:{day_type}:{weather}"

    sql = """
        SELECT background, surface, primary_color, secondary_color
        FROM color_palette
        WHERE palette_key = ?
    """

    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (key,))
            row = cur.fetchone()

            if row is None:
                return None

            return {
                "background": row[0],
                "surface": row[1],
                "primary": row[2],
                "secondary": row[3],
            }

def main():
    print(request_scheme("Morning", "Weekend", "Storm"))

if __name__ == "__main__":
    main()