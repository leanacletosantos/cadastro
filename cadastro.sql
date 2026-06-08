create database cadastro;

use cadastro;

create table usuarios_login (
ind int auto_increment primary key,
email varchar(300) not null,
senha varchar (300) not null
);

insert into usuarios_email (email, senha)
values ('comum@gmail.com', '1234');
insert into usuarios_email (email, senha)
values ('adm@ gmail.com',  '1234');
select *from usuarios_login;
