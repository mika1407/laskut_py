def etsi_kelvolliset_vahennyslaskut(tiedostonimi="laskut.txt"):
    """
    Etsii tiedostosta vähennyslaskut, joissa vähennettävä < 21 ja vähentäjä on yksinumeroinen.
    """
    kelvolliset_laskut = []

    try:
        with open(tiedostonimi, 'r') as tiedosto:
            for rivi in tiedosto:
                # Poistetaan rivinvaihtomerkit ja tyhjät välit rivin alusta/lopusta
                lasku_str = rivi.strip()
                
                # Varmistetaan, että rivi ei ole tyhjä ja sisältää vähennysmerkin
                if not lasku_str or '-' not in lasku_str:
                    continue
                
                # Erotellaan vähennettävä ja vähentäjä
                osat = lasku_str.split('-')
                
                # Oletetaan, että lasku on muotoa X-Y (kaksi osaa)
                if len(osat) != 2:
                    continue
                
                try:
                    vahennettava = int(osat[0])
                    vahentaja_str = osat[1]
                    vahentaja = int(vahentaja_str)
                    
                    # 1. Ehto: Vähennettävä on pienempi kuin 21 (x < 21)
                    ehto1 = vahennettava < 21
                    
                    # 2. Ehto: Vähentäjä on yksinumeroinen (0-9).
                    # Tarkistetaan merkkijonon pituus, joka on luotettavin tapa yksinumeroisuuden tarkistamiseen.
                    ehto2 = (len(vahentaja_str) == 1) and (vahentaja >= 0)
                    
                    # Jos molemmat ehdot täyttyvät, lisätään alkuperäinen lasku listaan
                    if ehto1 and ehto2:
                        kelvolliset_laskut.append(lasku_str)
                        
                except ValueError:
                    # Ohitetaan rivit, joissa luvut eivät ole kelvollisia
                    continue

    except FileNotFoundError:
        print(f"Virhe: Tiedostoa '{tiedostonimi}' ei löydy.")
        return []

    return kelvolliset_laskut

# Suoritus
if __name__ == "__main__":
    tulokset = etsi_kelvolliset_vahennyslaskut()
    
    if tulokset:
        print("✅ Kelvolliset vähennyslaskut:")
        for lasku in tulokset:
            print(f"- {lasku}")
    else:
        print("🔍 Ei kelvollisia laskuja löydetty tai tiedostoa ei ollut.")