/** Everything the engine can draw itself. One file per family in things/; later files win. */
import React from 'react';
import {R,go} from './things/kit';
import {basic} from './things/basic';
import {globe,globeColors} from './things/globe';
import {cells,cellsColors} from './things/cells';
import {anatomy,anatomyColors} from './things/anatomy';
import {places,placesColors} from './things/places';
import {story,storyColors} from './things/story';
import {drama,dramaColors} from './things/drama';
import {voyage,voyageColors} from './things/voyage';
import {machines,machinesColors} from './things/machines';
import {people,peopleColors} from './things/people';
import {haunts,hauntsColors} from './things/haunts';
import {press,pressColors} from './things/press';
const O:any={...basic,...globe,...cells,...anatomy,...places,...story,...drama,...voyage,...machines,...people,...haunts,...press};
const COL:any={...{virus:'#7a1fa8',cell:'#2f9fd6',bacterium:'#a7c832',globe:'#17a695',dna:'#4356e8',body:'#1b8f86',grave:'#e9a98c',skull:'#e9e2d6',leaves:'#1f8f5a',city:'#7b46c9',pill:'#e8425f'},...globeColors,...cellsColors,...anatomyColors,...placesColors,...storyColors,...dramaColors,...voyageColors,...machinesColors,...peopleColors,...hauntsColors,...pressColors};
export const Thing=({l,t}:any)=>{const K=O[l.kind];if(!K)return null;const id=((l.id||l.kind)+'').replace(/\W/g,'_')+'_'+(l._k||''),d=COL;
 const sick=l.sickAt!==undefined?go(t,l.sickAt,l.sickD||1.2)*(l.sick??1):(l.sick||0);return <K l={l} t={t+R(id)*(l.kind==='globe'||l.kind==='body'?0:5)*0} id={id} c={l.color||d[l.kind]} sick={sick}/>};
