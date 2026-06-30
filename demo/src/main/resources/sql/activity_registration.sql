create database if not exists social
    default character set utf8mb4
    collate utf8mb4_general_ci;

use social;

create table if not exists activity_registration (
    id int unsigned not null auto_increment comment '报名ID',
    user_id int unsigned not null comment '用户ID',
    activity_id varchar(64) not null comment '活动ID',
    activity_title varchar(100) not null comment '活动标题',
    attendee_name varchar(30) not null comment '报名人姓名',
    attendee_phone varchar(11) not null comment '报名人手机号',
    payment_method varchar(30) not null comment '支付方式',
    amount decimal(10, 2) not null default 0.00 comment '报名金额',
    remark varchar(200) null comment '报名备注',
    status tinyint not null default 1 comment '状态：1已报名 0已取消',
    create_time datetime not null default current_timestamp comment '创建时间',
    update_time datetime not null default current_timestamp on update current_timestamp comment '更新时间',
    cancel_time datetime null comment '取消时间',
    primary key (id),
    unique key uk_activity_registration_user_activity (user_id, activity_id),
    key idx_activity_registration_activity_id (activity_id),
    key idx_activity_registration_user_id (user_id)
) engine=InnoDB default charset=utf8mb4 comment='活动报名表';
