# FP-01: Monto elevado fuera del comportamiento habitual

Condición:
Cuando una transacción supera tres veces el promedio histórico del cliente y además ocurre fuera del horario habitual.

Acción recomendada:
CHALLENGE

Justificación:
La operación presenta comportamiento atípico y requiere validación adicional.

---

# FP-02: Transacción internacional con dispositivo nuevo

Condición:
Cuando una transacción se realiza desde un país distinto al habitual utilizando un dispositivo no registrado.

Acción recomendada:
ESCALATE_TO_HUMAN

Justificación:
La evidencia requiere revisión humana antes de tomar una decisión definitiva.

---

# FP-03: Merchant con alerta crítica externa

Condición:
Cuando el comercio asociado a la transacción presenta una alerta de riesgo HIGH proveniente de inteligencia externa.

Acción recomendada:
BLOCK

Justificación:
La evidencia externa permite aplicar un bloqueo preventivo por sospecha de fraude.