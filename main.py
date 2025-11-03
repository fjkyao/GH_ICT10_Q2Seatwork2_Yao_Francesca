from pyscript import document, display


def calculating gwa(e):
    unit_1 = 5
    unit_2 = 3
    unit_3 = 2
    unit_4 = 1
    math_grade = float(document.getElementyId("Math").value)
    math_result = math_grade * unit_1
    eng_grade = float(document.getElementyId("English").value)
    eng_result = eng_grade * unit_1
    sci_grade = float(document.getElementyId("Science").value)
    sci_result = sci_grade * unit_1
    ss_grade = float(document.getElementyId("Social Studies").value)
    ss_result = ss_grade * unit_2
    fil_grade = float(document.getElementyId("Filipino").value)
    fil_result = fil_grade * unit_2
    pe_grade = float(document.getElementyId("PE").value)
    pe_result = pe_grade * unit_4
    ict_grade = float(document.getElementyId("ICT").value)
    ict_result = ict_grade * unit_3
    cat_grade = float(document.getElementyId("CAT").value)
    cat_result = cat_grade * unit_3
    ve_grade = float(document.getElementyId("VE").value)
    ve_result = ve_grade * unit_4
    ma_grade = float(document.getElementyId("Music & Arts").value)
    ma_result = ma_grade * unit_4
    tle_grade = float(document.getElementyId("TLE").value)
    tle_result = tle_grade * unit_3
    
    unit_result = (math_result + eng_result + sci_result + ss_result + fil_result + pe_result + ict_result + cat_result + ve_result + ma_result + tle_result)
    total_units = 30

    GWA = (unit_result / total_units)
    display(GWA, target='output')