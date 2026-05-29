const salaPrecisa = document.getElementById('sala-precisa');
const btnLumos = document.getElementById('btn-lumos');

const pomoDeOuro = document.getElementById('pomo-de-ouro');

const diarioInput = document.getElementById('diario-Input');
const diarioResposta = document.getElementById('diario-resposta');

btnLumos.addEventListener ('click', () => {
    salaPrecisa.classList.toggle('lumos-active');

    if(salaPrecisa.classList.contains('lumos-active')) {
        btnLumos.innerText = 'NOX!!';
    } else{
        btnLumos.innerText = 'LUMOS!'
    }

});

pomoDeOuro.addEventListener('mouseenter', () => {
    const novaPosicaoX = Math.random() * 80;
    const novaPosicaoY = Math.random() * 80;

    pomoDeOuro.style.left = `${novaPosicaoX}%`;
    pomoDeOuro.style.top = `${novaPosicaoY}%`;
});


diarioInput.addEventListener('input', (event) => {

    const textoDigitado = event.target.value;

    if (textoDigitado === "") {
        diarioResposta.innerText = '...';
    } else {
        diarioResposta.innerText = `O diário absorveu: ${textoDigitado}"`;
    }
});

const btnPena = document.getElementById('btn-pena');

btnPena.addEventListener('click', () => {
    btnPena.innerText = 'A pena está flutuando!'
});

