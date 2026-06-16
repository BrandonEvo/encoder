'use strict';

const BLANK   = '';
const SPACE   = ' ';
const CERO    = 0;
const ERROR   = -1;
const SUCCESS = 1;
const WARNING = 2;
const INFO    = 3;
const PRIMARY = 4;
const KEY_ENTER = 13;

const ON  = 1;
const OFF = 0;

const GROUP_IN  = 1;
const GROUP_OUT = 2;

const MSG_TIMER = 1500;

const STATUS = { '200-OK'          : 200,
                '201-CREATED'      : 201,
                '205_RESET_CONTENT': 205,
                '302-FOUND'        : 302,
                '400-BAD-REQUEST'  : 400,
                '404-NOT-FOUND'    : 404,
                '423_LOCKED'       : 423,
              }