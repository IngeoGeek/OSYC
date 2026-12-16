"""Verificación de los cálculos de las preguntas CB (Ciencias Naturales: química y física).
Constantes: g = 9,8 m/s²; R = 0,082 atm·L/(mol·K); masas atómicas escolares
(H 1, C 12, O 16, Na 23, Ca 40, Cl 35,5); c(agua) = 4,18 J/(g·°C); c(Al) = 0,90 J/(g·°C);
calor de fusión del hielo 334 J/g; densidad del agua 1,00 g/cm³."""
import math
g=9.8; R=0.082
def ok(qid, calc, esperado, tol=0.006):
    rel=abs(calc-esperado)/max(abs(esperado),1e-12)
    print(f"{qid}: calculado {calc:.6g} vs opción {esperado} ->", "OK" if rel<=tol else "FALLA")
    assert rel<=tol, qid

# S01 CaCO3 + 2HCl -> CaCl2 + H2O + CO2
M_CaCO3=40+12+3*16; M_CO2=12+2*16
n_caco3=5.00/M_CaCO3; n_hcl=0.0400*2.0
lim_hcl = n_hcl/2 < n_caco3
assert lim_hcl
co2_teo=n_hcl/2*M_CO2
ok("CB-001 rendimiento correcto %",1.50/co2_teo*100,85.2)
ok("CB-001 distractor base CaCO3 %",1.50/(n_caco3*M_CO2)*100,68.2)
ok("CB-001 distractor sin 1:2 %",1.50/(n_hcl*M_CO2)*100,42.6)
ok("CB-002 CaCO3 sobrante g",(n_caco3-n_hcl/2)*M_CaCO3,1.00)
ok("CB-002 CO2 teórico g",co2_teo,1.76)

# S02 dilución y titulación
c_real=2.0*12.5/(250+12.5)
ok("CB-003 concentración real M",c_real,0.0952)
ok("CB-003 distractor razón invertida",0.10*262.5/250,0.105)
ok("CB-004 HCl real M",c_real*21.0/10.0,0.200)
ok("CB-004 HCl con rótulo M",0.10*21.0/10.0,0.210)
ok("CB-004 distractor razón invertida",c_real*10.0/21.0,0.0454)

# S03 pH
exc=0.0500*0.10-0.0400*0.10
ok("CB-005 pH correcto",-math.log10(exc/0.0900),1.95)
ok("CB-005 distractor volumen ácido",-math.log10(exc/0.0500),1.70)
# dilución extrema: [H+] ácido = 1e-8 M; x^2 - 1e-8 x - 1e-14 = 0
ca=1e-8; x=(ca+math.sqrt(ca**2+4e-14))/2
ok("CB-006 pH dilución 10^6",-math.log10(x),6.98)

# S04 gases
ok("CB-007 V a 80 °C mL",60*(80+273)/(20+273),72.3)
ok("CB-007 distractor Celsius mL",60*80/20,240)
ok("CB-007 distractor invertido mL",60*(20+273)/(80+273),49.8)
ok("CB-008 n mol",0.80*2.46/(R*300),0.0800)
ok("CB-008 distractor °C mol",0.80*2.46/(R*27),0.889)
ok("CB-008 distractor 1 atm mol",1.00*2.46/(R*300),0.100)

# S05 energías de ionización (valores de tabla, kJ/mol)
EI={"Mg":738,"Al":578}
assert EI["Mg"]>EI["Al"]; print("CB-009/010 Mg > Al en primera EI: OK")

# S06 conservación de la masa
ok("CB-012 CO2 escapado g",152.40-151.96,0.44)
ok("CB-012 mol CO2",(152.40-151.96)/M_CO2,0.0100)

# S07 cinemática (área bajo v-t)
d=0.5*4*8+6*8+0.5*2*8
ok("CB-013 desplazamiento m",d,72)
ok("CB-013 distractor base x altura",12*8,96)
ok("CB-013 distractor sin frenado",0.5*4*8+6*8,64)
ok("CB-014 rapidez media m/s",d/12,6.0)

# S08 Newton
m=20; F=100; mu=0.30
fr=mu*m*g
ok("CB-015 a m/s2",(F-fr)/m,2.06)
ok("CB-015 distractor sin fricción",F/m,5.0)
ok("CB-015 distractor masa por peso",(F-mu*m)/m,4.70)
ok("CB-016 desaceleración m/s2",mu*g,2.94)

# S09 energía con fricción
m=0.50; h=0.80; v=3.2
Ep=m*g*h; Ek=0.5*m*v**2
ok("CB-017 energía disipada J",Ep-Ek,1.36)
ok("CB-017 distractor sin cuadrado J",Ep-0.5*m*v,3.12)
ok("CB-017 distractor Ek J",Ek,2.56)
ok("CB-017 porcentaje disipado",(Ep-Ek)/Ep*100,34.7)
Ek2=2*Ek  # misma inclinación: trabajo de fricción y Ep se duplican
ok("CB-018 v a 1,60 m",math.sqrt(2*Ek2/m),4.53)
ok("CB-018 distractor ideal",math.sqrt(2*g*1.60),5.60)
ok("CB-018 distractor duplica v",2*v,6.4)

# S10 potencia y kWh
E_ducha=3500*0.25/1000; E_nev=150*10/1000
ok("CB-019 ducha kWh/día",E_ducha,0.875); ok("CB-019 nevera kWh/día",E_nev,1.5)
ok("CB-019 nevera kWh/mes",E_nev*30,45); ok("CB-019 ducha kWh/mes",E_ducha*30,26.25)
ahorro_kwh=(60-9)*5*30/1000
ok("CB-020 ahorro $",ahorro_kwh*900,6885)
ok("CB-020 distractor sin /1000 $",(60-9)*5*30*900,6885000)
ok("CB-020 distractor sin 30 días $",(60-9)*5/1000*900,229.5)

# S11 circuitos
R1,R2,V=4,12,12
I=V/(R1+R2)
ok("CB-021 P 12 ohm serie W",I**2*R2,6.75); ok("CB-021 P 4 ohm serie W",I**2*R1,2.25)
ok("CB-021 I serie A",I,0.75)
ok("CB-022 I total paralelo A",V/R1+V/R2,4.0)
ok("CB-022 P 4 ohm paralelo W",V**2/R1,36); ok("CB-022 P 12 ohm paralelo W",V**2/R2,12)

# S12 ondas
ok("CB-023 v sonido m/s",2*85/0.50,340)
ok("CB-023 distractor sin ida y vuelta",85/0.50,170)
ok("CB-024 lambda aire m",340/440,0.773)
ok("CB-024 lambda agua m",1480/440,3.36)
ok("CB-024 distractor razón invertida m",(340/440)*340/1480,0.178)
ok("CB-024 distractor f cambia Hz",440*1480/340,1915)

# S13 calor
ok("CB-025 meseta s",100*334/200,167)
Tf=(100*0.90*90+200*4.18*20)/(100*0.90+200*4.18)
ok("CB-026 Tf °C",Tf,26.8)
ok("CB-026 distractor solo masas",(100*90+200*20)/300,43.3)
ok("CB-026 distractor promedio",(90+20)/2,55.0)

# S14 flotación y presión
m_bloque=0.60*400  # g
ok("CB-027 empuje N",m_bloque/1000*g,2.35)
ok("CB-027 V sumergido salada cm3",m_bloque/1.20,200)
ok("CB-027 V sumergido dulce cm3",m_bloque/1.00,240)
ok("CB-027 distractor empuje 1,2x240",1.20*240/1000*g,2.82)
ok("CB-028 presión manométrica Pa",1000*g*2.5,24500)

# S16 eficiencia y recuperación de inversión
Q=1500*4.18*(98-18); E=2000*5*60
ok("CB-031 eficiencia %",Q/E*100,83.6)
ok("CB-031 distractor invertida %",E/Q*100,119.6)
ok("CB-031 distractor a 100 °C %",1500*4.18*(100-18)/E*100,85.7)
ahorro=20*(40-18)*8*20/1000*850
ok("CB-032 ahorro mensual $",ahorro,59840)
ok("CB-032 recuperación meses",20*25000/ahorro,8.36)
ok("CB-032 distractor tubo completo meses",20*25000/(20*40*8*20/1000*850),4.60)
ok("CB-032 distractor un tubo meses",25000/ahorro,0.418)

# S17 caída libre
acero=[0.62,0.70,0.61]; plast=[0.66,0.60,0.69]
ma=sum(acero)/3; mp=sum(plast)/3
ok("CB-034 media acero s",ma,0.643); ok("CB-034 media plástico s",mp,0.650)
ok("CB-034 rango acero s",max(acero)-min(acero),0.09); ok("CB-034 rango plástico s",max(plast)-min(plast),0.09)
ok("CB-034 t ideal 2 m s",math.sqrt(2*2/g),0.639)

# S20 péndulo
T1=2*math.pi*math.sqrt(0.50/g); T2=2*math.pi*math.sqrt(1.00/g)
ok("CB-039 T1 s",T1,1.42); ok("CB-039 T2 s",T2,2.01)
ok("CB-039 razón medida",2.01/1.42,1.415); ok("CB-039 raíz de 2",math.sqrt(2),1.414)
print("TODO OK")
# Comprobaciones adicionales de distractores y cifras de las justificaciones
ok("CB-006 [H+] total M",x,1.05e-7,tol=0.01)
ok("CB-019 distractor ducha en Wh",3500*0.25,875)
ok("CB-021 distractor reparto igual W",(I**2*(R1+R2))/2,4.5)
ok("CB-023 distractor doble corrección m/s",2*85/0.25,680)
ok("CB-027 distractor empuje con agua dulce N",200/1000*g,1.96)
ok("CB-034 diferencia de medias s",mp-ma,0.007,tol=0.05)
ok("CB-025 meseta en min",100*334/200/60,2.8,tol=0.01)
ok("CB-002 CaCO3 que reacciona g",n_hcl/2*M_CaCO3,4.00)
print("TODO OK (adicionales)")
