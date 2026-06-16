'use strict'
const cd = {}

cd.tools = new Tools();
cd.flash = new Flash();

/**
 * Mostrando formulario
 * Render to string
 */
cd.formBox = () => {
    const box = cd.tools.clone('div#main-box');

    if(box !== null){
        const onBefore = () => {
            box.innerHTML = null;
        }

        const onAfter = (_data) => {
            if(_data.hasOwnProperty('html') === true){
                box.innerHTML = _data['html'];
            }
        }

        cd.flash.run({
            'href'    : '/loadFormBox/',
            'onBefore': onBefore,
            'onAfter' : onAfter
        })
    }
}

/**
 * Generar código
 */
cd.validate = () => {
    const onAfter = (_data) => {
        console.log(_data);
        if(_data.hasOwnProperty('code') === true){
            if(_data.code == 200){
                // cd.tools.swal({'title':'PROCESO SATISFACTORIO', 'text':'Token generado', 'icon':'success'})
                cd.generateToken(_data.inf)
                console.log(_data.inf);
            }else{
                cd.tools.swal({'title':'ATENCIÓN', 'text': _data.msg, 'icon':'warning'})
            }
        }
    }

    cd.flash.run({
        'href'    : '/validateToken/',
        'onAfter' : onAfter
    })
}


cd.generateToken = (_data) => {
    const box = cd.tools.clone('div#main-box');
    console.log('generar token...');
    console.log(_data);

    const onBefore = () => {
        box.innerHTML = null
        cd.tools.watingDialog(true);
    }

    const onAfter = (_data) => {
        console.log('render to string token box');
        box.innerHTML = _data['html'];
        cd.tools.watingDialog(false);
    }


    if(box !== null){
        cd.flash.run({
            'href'     : '/generateToken/',
            'onBefore' : onBefore,
            'onAfter'  : onAfter,
            'form'     : _data
        }).then(() => {
            console.log('then sin utilizar');
        });
    }
}


/**
 * Mostrando disciplinas de una entidad municipal
 */
cd.onChangeEntidad = () => {
    const box        = cd.tools.clone('select#disciplina');
    const entidad_id = cd.tools.clone('select#entidad').value

    const onBefore = () => {
        box.innerHTML = null;
    }

    const onAfter = (_data) => {
        console.log(_data['html']);
        const disciplinas = _data['html'];

        disciplinas.forEach(function(disciplina) {
            var option = document.createElement('option');

            option.value       = disciplina.id;
            option.textContent = disciplina.descripcion;

            box.appendChild(option);
        });
    }

    if(box !== null){
        cd.flash.run({
            'href'    : '/getDisciplinas/',
            'onBefore': onBefore,
            'onAfter' : onAfter,
            'form'    : {'entidad_id': entidad_id}
        })
    }

}


/**
 * Mostrando niveles de una disciplina
 */
cd.onChangeDisciplina = () => {
    const box           = cd.tools.clone('select#ndisciplina');
    const disciplina_id = cd.tools.clone('select#disciplina').value;

    const onBefore = () => {
        box.innerHTML = null;
    }

    const onAfter = (_data) => {
        console.log(_data['html']);
        const niveles = _data['html'];

        niveles.forEach(function(ndisciplina) {
            var option = document.createElement('option');

            option.value       = ndisciplina.id;
            option.textContent = ndisciplina.descripcion;

            box.appendChild(option);
        });
    }

    if(box !== null){
        cd.flash.run({
            'href'    :'/getNdisciplinas/',
            'onBefore': onBefore,
            'onAfter' : onAfter,
            'form'    : {'disciplina_id':disciplina_id}
        })
    }
}


/**
 * Copiar token
 */
cd.copy = () => {
    var input = cd.tools.clone('input#token');

    input.select();
    document.execCommand('copy');
    // input.blur();

}


/**
 * Mostrar formulario al cargar el DOM
 */
document.addEventListener('DOMContentLoaded', () => {
    cd.formBox();
})