function validarCPF() {
    let cpf = document.getElementById("cpf").value
    let mensagem = document.getElementById("mensagem-cpf");

    cpf = cpf.replace(/\D/g, '');

    if (cpf.length === 11){
        mensagem.textContent = "CPF válido!";
        mensagem.style.color = "green";
        return true;
    }

    else {
        mensagem.textContent = "CPF inválido!";
        mensagem.style.color = "red";
        return false;
    }
}

function validarTelefone(){
    const telInput = document.getElementById("tel");
    const mensagem = document.getElementById("mensagem-tel");

    let telefone = telInput.value.replace(/\D/g, '');

    if (telefone.length > 2) {
        telefone = telefone.replace(/^(\d{2})(\d)/g, '($1) $2');
    }

    if (telefone.length > 10) {
        telefone = telefone.replace(/(\d{5})(\d{4})$/, '$1-$2');
    }

    telInput.value = telefone;

    if (telefone.length === 15) {
        mensagem.textContent = "Telefone válido!";
        mensagem.style.color = "green";
        return true;
    }

    else {
        mensagem.textContent = "Telefone inválido";
        mensagem.style.color = "red";
        return false;
    }


}

function validarData(){
    const dataInput = document.getElementById("data").value
    const mensagem = document.getElementById("mensagem-data");

    const hoje = new Date();

    if (!dataInput) {
        mensagem.textContent = "Informe uma data!";
        mensagem.style.color = "red";
        return false;
    }

    const [ano, mes, dia] = dataInput.split("-");
    const data = new Date(ano, mes - 1, dia);

    if (data > hoje){
        mensagem.textContent = "Data não pode ser futura!";
        mensagem.style.color = "red";
        return false;
    }

    if (isNaN(data.getTime())){
        mensagem.textContent = "Data inválida!";
        mensagem.style.color = "red";
        return false;
    }

    let idade = hoje.getFullYear() - data.getFullYear();
    const mesAtual = hoje.getMonth() - data.getMonth();

    if (mesAtual < 0 || (mesAtual === 0 && hoje.getDate() < data.getDate())){
        idade--;
    }
    if (idade < 18) {
        mensagem.textContent = "Menor de idade!";
        mensagem.style.color = "red";
        return false;
    }

    mensagem.textContent = "Data válida!";
    mensagem.style.color = "green";
    return true;

}

function validarTudo() {
    const cpfValido = validarCPF();
    const dataValida = validarData();
    const telefoneValido = validarTelefone();

    if (cpfValido && dataValida && telefoneValido) {
        alert("Cadastro válido!");
    }
    else {
        alert("Corrija os campos!");
    }
}

document.addEventListener("DOMContentLoaded", () => {
    const botao = document.getElementById("btn-cadastrar");

    botao.addEventListener("click", validarTudo);
});

document.addEventListener("DOMContentLoaded", () => {
    const inputCPF = document.getElementById("cpf");

    inputCPF.addEventListener("input", () => {
        let cpf = inputCPF.value.replace(/\D/g, "");

        cpf = cpf.slice(0, 11);

        cpf = cpf.replace(/^(\d{3})(\d)/, "$1.$2");
        cpf = cpf.replace(/^(\d{3})\.(\d{3})(\d)/, "$1.$2.$3");
        cpf = cpf.replace(/\.(\d{3})(\d)/, ".$1-$2");

        inputCPF.value = cpf
    })
})

document.addEventListener("DOMContentLoaded", () => {
    const inputTel = document.getElementById("tel");

    inputTel.addEventListener("input", validarTelefone);
})