const mensagem = document.getElementById('mensagem-joyce')
mensagem.innerText = 'ESTOU AQUI'; 
mensagem.style.color = '#eab308'

const laboratorio = document.querySelector('#laboratorio-hawkins')
laboratorio.style.backgroundColor = 'rgba(20, 0, 0, 0.5)';

const membrosClube = document.querySelectorAll('.membro');

membrosClube.forEach((membro) => {
    membro.innerText += '(Presente)';
    membro.style.color = '#818cf8';
});
console.log(membrosClube)

const titulo = document.getElementById('titulo')
titulo.innerText = 'Portal Aberto!';

const membro = document.getElementsByName('membro')
membro.length
console.log(membro)

const monstro = document.querySelector('#laboratorio-hawkins').querySelector('.monstro')
alert('Monstro')
console.log(monstro)

const clube = document.querySelectorAll('membro')
clube.forEach ((membro))
