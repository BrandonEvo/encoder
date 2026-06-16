'use strict';

class Flash extends Canvas{

  /**
   * Ejecuta la llamada a la promesa por medio del fetch
   *
   * @param {function} _cb_fetch
   */
  run = async (_attr={}) => {
    let result     = null;
    _attr.href     = _attr.hasOwnProperty('href')     == true ? _attr.href    : null;
    _attr.onBefore = _attr.hasOwnProperty('onBefore') == true ? _attr.onBefore: null;
    _attr.onAfer   = _attr.hasOwnProperty('onAfter')  == true ? _attr.onAfter : null;
    _attr.onFetch  = _attr.hasOwnProperty('onFetch')  == true ? _attr.onFetch : null;
    _attr.onError  = _attr.hasOwnProperty('onClose')  == true ? _attr.onError : null;
    _attr.onHidde = _attr.hasOwnProperty('onHidde') == true ? _attr.onHidde : null;
    _attr.form     = _attr.hasOwnProperty('form')     == true ? _attr.form    : null;

    if(_attr.href !== null) {  //--> cuando hay una url implicada
      if (typeof _attr.onBefore === 'function') {
        _attr.onBefore(_attr);
      }
      result = await fetch( _attr.href, {
        method: 'POST',
        body: this.dataForm( _attr.form),
        headers: {
          "X-CSRFToken"     : this.getCookie('csrftoken'),
          "X-Requested-With": "XMLHttpRequest",
        }

      }).then( response => response.json()).then( (_data) => {
        if( typeof _attr.onFetch === 'function') {
          _attr.onFetch( _data );
        }
        return _data;
      }).then( (_data) => {
        this.__render(_data, _attr.onAfter, _attr.onHidde);
        return _data;
      }).catch( (_err) => {
        this.swal({'title':'ERROR', 'icon':'error', 'text': _err}).finally( () => {
          if( typeof _attr.onError === 'function') {
            _attr.onError(_err);
          }
        }) ;
      });

    } else { //--> cuando no hay url implicada
      result = this.delay().then( () => {
        if(typeof _attr.onBefore === 'function') {
          _attr.onBefore( _attr);
        }
      }).then( () => {
        if( typeof _attr.onFetch === 'function') {
          _attr.onFetch( null );
        }
      }).then( () => {
        if(typeof _attr.onAfter === 'function') {
          _attr.onAfter(null);
        }
        return null;
      }).catch( (_err) => {
        const attr = {'title':'ERROR', 'icon':'error', 'text': _err};
        this.swal(attr).finally( () => {
          if( typeof attr.onError === 'function') {
            attr.onError();
          }
        });
      });
    }
    return result;
  }

  /**
   * Multi evaluar el parametro recibido y lo ejecuta
   *
   * @param {object} _data
   */
  __render = (_data, _onAfter, _onHidde) => {
    let attr = null;
    attr = (_data.hasOwnProperty('error')   === true) ? {'title':'ERROR'      , 'icon':'error'  , 'text':_data['error']}  : attr;
    attr = (_data.hasOwnProperty('info')    === true) ? {'title':'Info'       , 'icon':'info'   , 'text':_data['info']}   : attr;
    attr = (_data.hasOwnProperty('success') === true) ? {'title':'Atencion'   , 'icon':'success', 'text':_data['success']}: attr;
    attr = (_data.hasOwnProperty('warning') === true) ? {'title':'Advertencia', 'icon':'warning', 'text':_data['warning']}: attr;
    if( _data.hasOwnProperty('timer') === true) {
      attr['timer'] = _data['timer'];
    }

    if( attr !== null) {
      this.delay().then(() => {
        if( typeof _onAfter === 'function') {
          _onAfter(_data);
        }
      }).finally( () => {
        this.swal( attr).finally( () => {
          if (typeof _onHidde === 'function') {
            _onHidde(_data);
          }
        });
      })
    } else {
      if( typeof _onAfter === 'function') {
        _onAfter(_data);
      }
    }
    return null;
  }
}