"use strict";

function prazoUtil(iso){
  const d=new Date(iso+"T12:00:00"); let faltam=3;
  while(faltam>0){d.setDate(d.getDate()+1);
    if(d.getDay()>=1&&d.getDay()<=5) faltam--;}
  return d.toLocaleDateString("pt-BR");
}
function calcular(v){
  const itens=[["inventario","Inventário"],["canal","Canal do encarregado"],
    ["registro","Registro de incidentes"],["medidas","Medidas de segurança"],
    ["treinamento","Treinamento"],["contratos","Contratos com operadores"]];
  const feitos=itens.filter(i=>v[i[0]]).length;
  const faltam=itens.filter(i=>!v[i[0]]).map(i=>i[1]);
  const linhas=["Prontidão: "+Math.round(100*feitos/6)+" por cento ("+feitos+" de 6).",
    faltam.length?"Falta: "+faltam.join(", ")+".":"Nada falta neste recorte.",
    "Registro de incidente guardado por 5 anos."];
  if(v.ciencia) linhas.push("Comunicar até "+prazoUtil(v.ciencia)+" (3 dias úteis da ciência).");
  return {titulo:"Prontidão para a fiscalização",linhas,selo:"ANPD 02/01/2027"};
}

function mostrar(r) {
  const caixa = document.getElementById("resultado");
  caixa.setAttribute("aria-busy", "false");
  caixa.replaceChildren();
  if (r.erro) {
    const p = document.createElement("p");
    p.className = "erro"; p.textContent = r.erro; caixa.append(p); return;
  }
  const h = document.createElement("h3"); h.textContent = r.titulo;
  const selo = document.createElement("p"); selo.className = "selo-tipo";
  selo.textContent = r.selo || "";
  const ul = document.createElement("ul");
  for (const linha of r.linhas) {
    const li = document.createElement("li"); li.textContent = linha; ul.append(li);
  }
  caixa.append(h, selo, ul);
}
document.getElementById("btn-calcular").addEventListener("click", () => {
  const caixaEstado = document.getElementById("resultado");
  caixaEstado.setAttribute("aria-busy", "true");
  caixaEstado.replaceChildren(Object.assign(document.createElement("p"), {className: "carregando", textContent: "Carregando a conferencia de prontidao..."}));
  mostrar(calcular({
    inventario: document.getElementById("f-inventario").type === "checkbox" ? document.getElementById("f-inventario").checked : document.getElementById("f-inventario").value,
    canal: document.getElementById("f-canal").type === "checkbox" ? document.getElementById("f-canal").checked : document.getElementById("f-canal").value,
    registro: document.getElementById("f-registro").type === "checkbox" ? document.getElementById("f-registro").checked : document.getElementById("f-registro").value,
    medidas: document.getElementById("f-medidas").type === "checkbox" ? document.getElementById("f-medidas").checked : document.getElementById("f-medidas").value,
    treinamento: document.getElementById("f-treinamento").type === "checkbox" ? document.getElementById("f-treinamento").checked : document.getElementById("f-treinamento").value,
    contratos: document.getElementById("f-contratos").type === "checkbox" ? document.getElementById("f-contratos").checked : document.getElementById("f-contratos").value,
    ciencia: document.getElementById("f-ciencia").type === "checkbox" ? document.getElementById("f-ciencia").checked : document.getElementById("f-ciencia").value
  }));
});
mostrar(calcular({
    inventario: document.getElementById("f-inventario").type === "checkbox" ? document.getElementById("f-inventario").checked : document.getElementById("f-inventario").value,
    canal: document.getElementById("f-canal").type === "checkbox" ? document.getElementById("f-canal").checked : document.getElementById("f-canal").value,
    registro: document.getElementById("f-registro").type === "checkbox" ? document.getElementById("f-registro").checked : document.getElementById("f-registro").value,
    medidas: document.getElementById("f-medidas").type === "checkbox" ? document.getElementById("f-medidas").checked : document.getElementById("f-medidas").value,
    treinamento: document.getElementById("f-treinamento").type === "checkbox" ? document.getElementById("f-treinamento").checked : document.getElementById("f-treinamento").value,
    contratos: document.getElementById("f-contratos").type === "checkbox" ? document.getElementById("f-contratos").checked : document.getElementById("f-contratos").value,
    ciencia: document.getElementById("f-ciencia").type === "checkbox" ? document.getElementById("f-ciencia").checked : document.getElementById("f-ciencia").value
}));
