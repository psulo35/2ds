aliancaRebelde = ["Luke Skywalker", "Leia Organa", "Han Solo"]
console.log ("Esquadrão inicial: ", aliancaRebelde);
console.log(aliancaRebelde[1])


aliancaRebelde.push("Chewbacca");
console.log("Reforços chegaram:", aliancaRebelde)


aliancaRebelde.unshift("Lando Calrissian");
console.log("Um velho amigo se juntou à causa:", aliancaRebelde)


aliancaRebelde.pop();
console.log("Chewie foi consertar a Falcon...", aliancaRebelde)


aliancaRebelde.shift();
console.log("Lando foi cuidar de Bespin...", aliancaRebelde)

const millenniumFalcon = {
    nome: "Millennium Falcon",
    piloto: "Han Solo",
    "anos  de Fabricação": 60
}

console.log(millenniumFalcon)

millenniumFalcon.copiloto = "Chewbacca";

console.log("Ano:", millenniumFalcon['anos  de Fabricação']);

const temHypedrive = 'hyperdrive' in millenniumFalcon;
console.log(`A nave possui un hyperdrive? ${temHypedrive}`);

const droids = [
    { nome : "R2-D2", funcao: "Astromêcanico" },
    { nome : "C-3PO", funcao: "Protocolo"}
];

droids[0].funcao = "Herói da Aliança";
console.log("Função do R2-D2 atualizada:", droids[0])
