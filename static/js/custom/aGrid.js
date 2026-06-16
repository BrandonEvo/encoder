'use strict';


class Grid extends Tools {

  __Filter = null;
  __onReset = null;

  /**
   * ejecuta la busqueda de las filas validas de una tabla
   * segun indica el valor del mismo.
   */
  iSearch = (_name, _call = {}) => {
    this.__onFilter = (_call.hasOwnProperty('onFilter') === true ? _call.onFilter : null);
    this.__onReset = (_call.hasOwnProperty('onReset') === true ? _call.onReset : null);
    const _tag = this.clone('input#seek-' + _name);
    const _grid = this.clone('tbody#tbody-' + _name);
    if (_tag !== null && typeof _tag === 'object' && _tag.tagName === 'INPUT') {
      this.delay().then(() => {
        if (_grid !== null && typeof _grid === 'object' && _grid.tagName === 'TBODY') {
          this.delay().then(() => {
            this.__resetGrid(_grid);
          }).finally(() => {
            if (_grid.rows.length > CERO) {
              _tag.addEventListener('input', (_e) => {
                this.stopBubble(_e);

                switch (_e.inputType) {
                  case 'insertText':
                    this.__iSearchRender(_e.target, _grid);
                    break;
                  case 'deleteContentBackward':
                    this.__iSearchRender(_e.target, _grid);
                    break;

                  case 'insertFromPaste':
                    this.__iSearchRender(_e.target, _grid);
                    break;

                  case 'deleteContentForward':
                    this.__resetGrid(_grid);
                    break;
                }
              });
            } else {
              this.__resetGrid(_grid);
            }
          });
        } else {
          this.__resetGrid(_grid);
        }
      }).finally(() => {
        _tag.focus();
      });
    }
  }

  /**
   * Renderiza el grid segun su condicion
   *
   * @param {object} _tag
   * @param {object} _grid
   */
  __iSearchRender = (_tag, _grid) => {
    let val = _tag.value;
    if (_grid.rows.length > CERO) {
      val = val.toLowerCase();
      val = this.__removeAccents(val);
      const opts = val.split(SPACE);
      this.delay().then(() => {
        Array.from(_grid.rows).forEach((_row) => {
          const content = this.__removeAccents(_row.textContent.toLowerCase());
          const seek    = this.__colContent(_row);

          if (val.length > CERO) {
            let step = CERO;
            let sel = CERO;
            if (opts.length > 0) {
              opts.forEach((_opt) => {
                if (_opt.length > 0) {
                  _opt = _opt.toLowerCase();
                  _opt = this.__removeAccents(_opt);
                  sel += (content.indexOf(_opt) >= CERO || seek.indexOf(_opt) >= CERO) ? 1 : CERO;
                  step += 1;
                }
              });
            }
            const found = (step > 0 && step == sel);
            _row.style.display = (found == true) ? BLANK : 'none';
          } else {
            _row.style.display = BLANK;
          }
        });
      }).finally(() => {
        this.__filter(_grid);
      });
    }
  }

  /**
   *
   * @param {object} _row
   * @returns
   */
  __colContent = (_row) => {
    let ret = [];
    if( _row.cells.length > CERO) {
      const cols = _row.querySelectorAll('td');
      if(cols !== null) {
        cols.forEach( (_e) => {
          if(_e.dataset.hasOwnProperty('seek') === true) {
            ret.push( _e.dataset.seek) ;
          }
        });
      }
    }
    return ret.toString('|');
  }



  /**
   * ejecuta el callback de filtro
   *
   * @param {object} _grid
   */
  __filter = (_grid) => {
    if (typeof this.__onFilter === 'function') {
      let rows = [];
      if (_grid !== null) {
        const ret = [];
        Array.from(_grid.rows).forEach((_row) => {
          if (_row.style.display === BLANK) {
            ret.push(_row);
          }
        });
        this.__onFilter(ret);
      } else {
        this.__onFilter(null);
      }
    }
  }

  /**
   * reinicia el detalle
   *
   * @param {object} _grid
   */
  __resetGrid = (_grid) => {
    if (_grid !== null) {
      this.delay().then(() => {
        Array.from(_grid.rows).forEach((_row) => {
          _row.style.display = BLANK;
        });
      }).then(() => {
        this.__filter(_grid);
      }).finally(() => {

        if (typeof this.__onReset === 'function') {
          this.__onReset();
        }
      })
    } else {
      this.delay().then(() => {
        if (typeof this.__onFilter === 'function') {
          this.__onFilter(null);
        }
      }).finally(() => {
        if (typeof this.__onReset === 'function') {
          this.__onReset();
        }
      });
    }
  }

  /**
   * Remueve caracteres como acentos, tildes, etc
   *
   * @param {string} _str
   * @returns
   */
  __removeAccents = (_str) => {
    return _str.normalize("NFD").replace(/[\u0300-\u036f]/g, "");
  }
}