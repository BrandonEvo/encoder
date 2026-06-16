'use strict';

class Tools extends Canvas {

  /**
   * descubrir si el objecto recibido es una promesa
   * @param {object} _obj
   * @returns
   */
  isPromise = (_obj = null) => {
    return (_obj !== null && typeof _obj === 'object' && typeof _obj.then === 'function' && typeof _obj.catch === 'function');
  }

  /**
   * verifica si el proceso de crud esta activo
   */
  crudActive = () => {
    let dev = false;
    const crud = document.querySelector("div[data-tag='box-crud'");
    if(crud !== null) {
      dev = ! crud.classList.contains('d-none');
    }
    return dev;
  };

  /**
   * evita la propagacion de click
   *
   * @param {evento DOM} _e
   */
  stopBubble = (_e) => {
    _e.stopImmediatePropagation();
    _e.preventDefault();
    _e.stopPropagation();
  }

  /**
   * Asigna el foco al elemento descubierto
   * siempre y cuando sea un INPUT, SELECT, TEXTAREA
   * o cualquier otro elemento que permita el ingreso de datos
   *
   * @param {string} _tag
   */
  setFocus = (_tag) =>  {
    if (typeof _tag === 'string' && _tag.length > CERO) {
      let obj = null;
      try {
        obj = document.querySelector('#' + _tag);
        obj = (obj !== null) ? obj : document.querySelector(_tag);
      } catch (_e) {
        obj = null;
      }

      if(obj !== null) {
        if(['INPUT', 'SELECT', 'TEXTAREA'].includes(obj.nodeName) === true) {
          this.delay(0.66).then( () => {
            obj.focus();
          });
        }
      }
    }
  }

  setValue = (_tag, _value) =>  {
    if( typeof _tag === 'string' && _tag.length > CERO) {
      let obj = null;
      try {
        obj = document.querySelector('#'+_tag);
        obj = (obj !== null) ? obj: document.querySelector(_tag);
      } catch (_e) {
        obj = null;
      }

      if(obj !== null) {
        if(['INPUT', 'SELECT', 'TEXTAREA'].includes(obj.nodeName) === true) {
          obj.value = _value;
          if(obj.type == 'checkbox') {
            obj.checked = (_value == 1)
          }
        } else {
          obj.innerHTML = _value;
        }
      }
    }
  }

  /**
   * obtiene el valor de un objeto
   *
   * @param {string} _tag
   * @returns
   */
  getValue = (_tag) => {
    let val   = null;
    if( typeof _tag === 'string' && _tag.length > CERO) {
      let obj = null;
      try {
        obj = document.querySelector('#'+_tag);
        obj = (obj !== null) ? obj: document.querySelector(_tag);
      } catch(_e) {
        obj = null;
      }

      if( obj !== null) {
        const node = obj.nodeName;

        if( ['INPUT', 'SELECT', 'TEXTAREA'].includes(node) === true) {
          val = obj.value;
        } else {
          val = obj.innerHTML;
        }
      }
    }
    return val;
  }

  /**
   * inicializar el contenido del elemento
   * @param {object} _tag
   */
  clean = ( _tag) => {
    if (typeof _tag === 'string' && _tag.length > CERO) {
      let obj = null;
      try {
        obj = document.querySelector('#' + _tag);
        obj = (obj !== null) ? obj : document.querySelector(_tag);
      } catch (_e) {
        obj = null;
      }

      if (obj !== null) {
        const node = obj.nodeName;

        if (['INPUT', 'SELECT', 'TEXTAREA'].includes(node) === true) {
          obj.value = null;
          if(node === 'SELECT') obj.innerHTML = null;
        } else {
          obj.innerHTML = null;
        }
      }
    }
  }


  /**
   * instanciar un elemento del DOM
   */
  clone = (_tag=null) => {
    let dev = null;
    let obj = null;

    if( typeof _tag === 'string' && _tag.length > CERO) {
      try {
        obj = document.querySelector('#'+_tag);
        obj = (obj !== null) ? obj: document.querySelector(_tag);
      } catch(_e) {
        obj = null;
      }
      dev = (obj !== null) ? obj: dev;
    }
    return dev;
  }

  onClickFile = (_id) => {
    const file = document.querySelector('input#'+_id);
    if( file !== null) {
      file.click();
    }
  }

  /**
   * Selecciona / deselecciona las filas de un grid
   * @param {int} _id
   * @param {int} _row
   */
  activeRow = (_id=CERO, _row=null) =>{
    const body = document.querySelector("tbody#tbody-"+_id);

    if(body !== null) {
      if( _row == null) {
        Object.keys(body.rows).forEach( (_idx) => {
          body.rows[_idx].classList.remove('table-active');
        });
      } else {
        const row = body.querySelector("tr[data-row='"+_row+"'");
        if(row !== null) {
          row.classList.add('table-active');
        }
      }
    }
  }

  /**
   * abrir la ventana modal de Bootstrap
   *
   * @param {object} _obj
   */
  modalOpen = (_obj) => {
    if(_obj !== null && typeof _obj === 'object') {
      return this.delay().then(() => {
        const pop = new bootstrap.Modal(_obj, {});
        pop.show();
      });
    } else {
      return this.delay();
    }
  }

  /**
   * convertir un dato float a money
   *
   * @param {float} _val
   * @returns
   */
  toMoney = (_val) => {
    _val = _val.toFixed(2);
    let  mask = _val.toString()
    const pos = mask.split('.');
    const int = (pos.hasOwnProperty('0') === true) ? pos[0]: CERO;
    const dec = (pos.hasOwnProperty('1') === true) ? pos[1]: CERO;
    const cap = Array.from(int).reverse();

    let com = CERO;
    let bod = [];

    cap.forEach( (_i, _k) => {
      const pos = _k + 1;
      com += 1;
      bod.push(_i);
      if(com >= 3 && pos < cap.length) {
        bod.push(',');
        com = CERO;
      }
    });
    bod = Array.from(bod).reverse();
    return 'Q. '+bod.join(BLANK)+'.'+dec;
  }
}