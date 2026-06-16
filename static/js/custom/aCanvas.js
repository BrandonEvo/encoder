'use strict';

class Canvas{

  /**
   * Poner un mensaje en la pantalla
   * @param {string} _title
   * @returns
   */
  swal = async ( _parm = {}) => {
    _parm.title    = _parm.hasOwnProperty('title')    === true ? _parm.title: 'INFORMACION';
    _parm.text     = _parm.hasOwnProperty('text')     === true ? _parm.text : '';
    _parm.icon     = _parm.hasOwnProperty('icon')     === true ? _parm.icon : 'info';
    _parm.timer    = _parm.hasOwnProperty('timer')    === true ? _parm.timer: MSG_TIMER;
    _parm.toast    = _parm.hasOwnProperty('toast')    === true ? _parm.toast: false;
    _parm.position = _parm.hasOwnProperty('position') === true ? _parm.position: 'center';

    const attr = {
      padding: '05rem',
      toast:      _parm.toast,
      title:      _parm.title,
      icon:       _parm.icon,
      text:       _parm.text,
      timer:      _parm.timer,
      position:   _parm.position,
      heightAuto: false,
      timerProgressBar: true,
      confirmButtonText: 'Continuar',
      stopKeydownPropagation: true,

      customClass: {
        popup: 'shadow-bold',
      },
    }
    return await Swal.fire( attr);
  }

  /**
   * Emitir un mensaje de ERROR
   *
   * @param {string} _msg
   * @returns
   */
  danger = (_msg) => {
    return this.swal({'title':'ERROR', 'text':_msg, 'icon':'error'});
  }

  /**
   * Emitir un mensaje de INFORMACION
   *
   * @param {string} _msg
   * @returns
   */
  info = (_msg) => {
    return this.swal({ 'title': 'INFO', 'text': _msg, 'icon': 'info' });
  }

  /**
   * Emitir un mensaje de ADVERTENCIA
   *
   * @param {string} _msg
   * @returns
   */
  warning = (_msg) => {
    return this.swal({ 'title': 'ATENCION', 'text': _msg, 'icon': 'warning' });
  }

  /**
     * Emitir un mensaje de ERROR
     *
     * @param {string} _msg
     * @returns
     */
  success = (_msg) => {
    return this.swal({ 'title': 'PROCESO COMPLETADO', 'text': _msg, 'icon': 'success' });
  }

  /**
   * retrasa la ejecución del proceso en segundos
   * trasladados como argumento en unidades
   *
   * @param {integer} _time
   * @returns
   */
  delay = async (_ms=0) => {
    return await new Promise((_res) => setTimeout(_res, (_ms * 1000)));
  }


  /**
   * Obtiene un valor de una cokie localizada por su nombre
   * enviado como argunento.
   * el origen de esta function esta en
   * https://docs.djangoproject.com/es/3.2/ref/csrf/
   * de la documentación de django 3.2
   *
   * @param {string} _name
   * @returns
   */
  getCookie = (_name) => {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
      const cookies = document.cookie.split(';');
      for (let i = 0; i < cookies.length; i++) {
        const cookie = cookies[i].trim();

        if (cookie.substring(0, _name.length + 1) === (_name + '=')) {
            cookieValue = decodeURIComponent(cookie.substring(_name.length + 1));
            break;
        }
      }
    }
    return cookieValue;
  }

  /**
   * integra las variables que seran enviadas
   * en el metodo POST asociadas a la forma activa
   * @param {object} _parm
   * @returns object
   */
  dataForm = (_parm) => {

    const form   = document.querySelector('form');
    const result = new FormData(form);

    if( _parm !== null) {
      Object.keys(_parm).map( (_e) => {
        result.append(_e, _parm[_e]);
      });
    }
    return result;
  }

  /**
   * permite crear movimiento al logotipo para poder
   * ser usado como señal de espera.
   *
   * @param {boolean} _status
   */
  spinFlip = async (_status=true) => {
    const logo = await document.querySelector("img[data-tag='nav-logo']");
    if(logo !== null) {
      if(_status === true) {
        logo.classList.add('fa-flip');
      } else {
        logo.classList.remove('fa-flip');
      }
    }
  }

  /**
   *
   * @param {object} _parm
   */
  sliderNote = async (_parm={}) => {
    const bar     = document.querySelector('div#navbarAGD');
    const slider  = document.querySelector("div[data-tag='slider-note']");
    const btn     = document.querySelector("button[data-tag='nav-btn']");
    const visible = (btn !== null && btn.clientHeight > 0 );

    _parm.open    = _parm.hasOwnProperty('open')    == true ? _parm.open   : false;
    _parm.html    = _parm.hasOwnProperty('html')    == true ? _parm.html   : BLANK;
    _parm.onClose = _parm.hasOwnProperty('onClose') == true ? _parm.onClose: null;
    _parm.onShow  = _parm.hasOwnProperty('onShow')  == true ? _parm.onShow : null;

    if( slider !== null) {

      const box = slider.querySelector("div[data-tag='slider-box']");

      this.delay().then( () => {
        box.innerHTML = null;

      }).then( () => {
        if(visible === true) {
          bar.classList.remove('show');
        }

      }).then( () => {
        if( _parm.open === false ) {
          box.innerHTML = null;
          slider.classList.toggle('slider-off');
        }
      }).finally( () => {

        if(_parm.open === true) {
          this.delay().then( () => {
            slider.classList.remove('slider-off');
          }).then( () => {
            if(_parm.html.length > 0) {
              this.delay().then( () => {
                box.innerHTML = _parm.html;
              }).finally(async () => {
                this.keyESC();
                if( typeof _parm.onShow === 'function') {
                  await _parm.onShow();
                }
              });
            }
          }).finally(async () => {
            if( typeof _parm.onClose === 'function') {
              await _parm.onClose();
            }
          });
        } else {
          slider.classList.add('slider-off');
          box.innerHTML = null;
        }
      });
    }
  }

  /**
   * cerrar el slider-note si esta abierto
   */
  sliderClose = async () => {
    const slider = document.querySelector("div[data-tag='slider-note'");
    if(slider !== null) {
      await this.delay().then(() => {
        const box    = slider.querySelector("div[data-tag='slider-box']");
        if(box !== null) {
          box.innerHTML = null;
        }
      }).then( () => {
        if( slider !== null && slider.clientWidth > 3) {
          slider.classList.add('slider-off');
        }
      }).finally( () => {
        this.onSliderClose();
      });
    }
  }

  /**
   * descubrir que pulso la tecla de ESC
   * cierra el slider-note en caso esta visible.
   */
  keyESC = () => {
    const can = this;
    window.document.addEventListener('keydown', function(event){
      if(event.key === "Escape"){
        can.sliderClose();
      }
    });
  }

  /**
   * activa / inactiva
   * los paneles de desktop y crud
   */
  crud = () => {
    let   rev  = null;
    const desk = document.querySelector("div[data-tag='box-desktop']");
    const crud = document.querySelector("div[data-tag='box-crud'");

    if(desk !== null && crud !== null) {
      const on = crud.classList.contains('d-none');
      rev = this.delay().then( () => {
        if(on ===  true) {
          crud.innerHTML = null;
        }
      }).then( () => {
        desk.classList.toggle('d-none');
        crud.classList.toggle('d-none');
      }).then( () => {
        return {'desk':desk, 'crud':crud};
      });
    }
    return rev;
  }

  /**
   * reubica el foco al inicio del proyecto
   */
  home = async () => {
    await this.delay().then( () => {
      this.watingDialog(true);
    }).then( () => {
      window.document.location.href = '/';
    }).finally( () => {
      this.watingDialog(false);
    });
  }

  /**
   * enciende / apaga la pantalla de espera
   * @param {boolean} _display
   */
  watingDialog = async (_display=false) => {
    const box = document.querySelector('div#waiting-dialog');
    const bar = document.querySelector("object[data-tag='progress-line'");

    if( box !== null ) {

      await this.delay().then(()=>{
        if (_display === true) {
          box.classList.remove('d-none');
        }

      }).finally( () => {

        if (_display === false) {
          this.delay(0.15).finally( () => {
            box.classList.add('d-none');
          });
        }

      });
    }
  }

  /**
   *
   * @param {integer} _id
   */
  onSelectFile = (_id) => {
    const file = document.querySelector('input#'+_id);
    const lab  = document.querySelector('#lab-'+_id);
    const par  = file.parentElement;
    const dt   = new DataTransfer();
    if( lab !== null && file !== null && file.tagName === 'INPUT' && file.getAttribute('type') === 'file') {
      if( file.files[0]['type'].toLowerCase() == 'application/pdf') {
        lab.innerHTML = file.files[0].name;
        par.title     = file.files[0].name;
      } else {
        this.danger('Archivo seleccionado debe ser de tipo PDF').finally( () => {
          file.files    = dt.files;
          lab.innerHTML = null;
          par.title     = null;
        });
      }
    }
  }

  onSliderClose = () => {}

}


/**
 * Preloader /Home
 */
function loadFunction() {
  const canv = new Canvas()
  let   path = window.location.pathname

  if( path == '/') {
    canv.delay(1).finally( () => {
      var preloader = document.getElementById("preloader");
      var homeD     = document.getElementById("homeD");

      if (preloader !== null){
        preloader.style.display = "none";
        homeD.style.display     = "block";
      }else{
        console.log("No se enconto el elemento preload");
      }
    });
  }
}

