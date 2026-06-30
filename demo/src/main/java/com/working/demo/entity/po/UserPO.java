package com.working.demo.entity.po;

import lombok.Data;

import java.time.LocalDateTime;

@Data
public class UserPO {

    private Integer id;

    private String name;

    private String phone;

    private String password;

    private String salt;

    private String community;

    private String room;

    private Integer status;

    private LocalDateTime createTime;

    private LocalDateTime updateTime;
}
