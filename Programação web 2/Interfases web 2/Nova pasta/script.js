let localizacaoAtual = "Torre dos vingadores ";
console.log("Equipe reportando de:", localizacaoAtual);

localizacaoAtual = "Wakanda";
console.log("Nova localização:", localizacaoAtual);

const lider = "Capitão América";

alert("Iniciando Protocolo do Recrutamento de Novos Vingadores...");

const nomeRecruta = prompt("Qual o seu codinome de herói?");
const poderRecruta = prompt("Descreva seu poder principal");

const aceitaTermos = confirm("Você jura proteger a terra e seguir as ordens da S.H.I.E.L.D.?")

console.log(`
    --- FICHA DE RECRUTAMENTO ---
    Codinome: ${nomeRecruta}
    Poder: ${poderRecruta}
    Aceito os Termos: ${aceitaTermos}
    ----------------------------
`);

alert("Recruta " + nomeRecruta + ", seus dados foram enviados para Nick Fury. Aguarde Por Favor.");



// tarefa

let meuVingador = "Homem-Aranha"
const joiasDoInfinito = 6
const hulkEsmaga = true
console.log(`
    --- FICHA DE RECRUTAMENTO ---
    Homem-Aranha: ${meuVingador}
    joiasDoInfinito: ${6}
    hulkEsmaga: ${true}
    ----------------------------
`);

let  nomeAgente = "Paulo"
let  nivelAgente = 16
console.log(`
    --- FICHA DE RECRUTAMENTO ---
    Nome Agente: ${nomeAgente}
    Nivel Agente: ${nivelAgente }
    ----------------------------
`);









const nomePerso = prompt("Qual é o seu nome");
const planetAbtavel = prompt("Em qual planeta você abta");
const vilaoHeroi = confirm ("Você é um vilão (Sim ou Não)");
if (vilaoHeroi) {
    alert(`ALERTA VERMELHO: ${nomePerso} do planeta ${planetAbtavel} é uma ameaça`)
}
    else (vilaoHeroi) { 
        alert()
    };
