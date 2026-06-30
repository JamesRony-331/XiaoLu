package com.working.demo.entity.po;

import lombok.Data;

import java.time.LocalDateTime;

@Data
public class NoticePO {

    private Integer id;

    private String noticeId;

    private String title;

    private String content;

    private LocalDateTime publishTime;

    private Integer status;

    private Integer sort;

    private LocalDateTime createTime;

    private LocalDateTime updateTime;
}
