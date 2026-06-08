create database cadastro;

use cadastro;

create table usuarios_login (
ind int auto_increment primary key,
email varchar (300) unique not null,
senha varchar (300) not null,
tipo varchar (20) not null
);

insert into usuarios_login (email, senha, tipo)
values ('comum@gmail.com', '1234', 'comum');
insert into usuarios_login (email, senha, tipo)
values ('adm@gmail.com', '1234', 'admin');
select *from usuarios_login;
